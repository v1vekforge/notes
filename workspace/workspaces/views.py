from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction
from django.db.models import Q
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST, require_safe

from .account_views import send_verification
from .forms import MoveForm, PageForm, RegisterForm, WorkspaceForm
from .models import Page, PageVisit, Workspace


def _owned(request, space):
    return get_object_or_404(Workspace, pk=space, owner=request.user)


def _active(space):
    return space.pages.filter(deleted_at__isnull=True)


def _context(request, space=None):
    activity = PageVisit.objects.filter(account=request.user, page__workspace__owner=request.user,
                                        page__deleted_at__isnull=True)
    if space:
        activity = activity.filter(page__workspace=space)
    return {"spaces": request.user.workspaces.all(), "space": space,
            "favourites": activity.filter(favourite=True).select_related("page")[:10],
            "recent": activity.filter(last_seen__isnull=False).order_by("-last_seen").select_related("page")[:10],
            "roots": _active(space).filter(parent=None)[:100] if space else []}


def _lineage(page):
    lineage, seen, current = [], {page.pk}, page.parent
    while current is not None:
        if current.pk in seen or current.workspace_id != page.workspace_id or current.deleted_at:
            raise Http404
        seen.add(current.pk)
        lineage.append(current)
        current = current.parent
    return lineage[::-1]


def _form_data(request):
    return request.POST if request.method == "POST" else None


def register(request):
    if request.user.is_authenticated:
        return redirect("home")
    form = RegisterForm(_form_data(request))
    if form.is_valid():
        try:
            with transaction.atomic():
                user = form.save()
                Workspace.objects.create(owner=user, name="Personal workspace")
        except IntegrityError:
            form.add_error("email", "This email is already registered.")
        else:
            login(request, user)
            send_verification(request, user)
            return redirect("verification_pending")
    return render(request, "workspaces/form.html", {"form": form, "heading": "Create an account"})


@login_required
@require_safe
def home(request):
    return render(request, "workspaces/home.html", _context(request))


@login_required
def workspace_add(request):
    form = WorkspaceForm(_form_data(request))
    if form.is_valid():
        record = form.save(commit=False)
        record.owner = request.user
        record.save()
        return redirect("workspace", record.pk)
    return render(request, "workspaces/form.html", {**_context(request), "form": form, "heading": "New workspace"})


@login_required
def workspace_edit(request, space):
    record = _owned(request, space)
    form = WorkspaceForm(_form_data(request), instance=record)
    if form.is_valid():
        form.save()
        return redirect("workspace", space)
    return render(request, "workspaces/form.html", {**_context(request, record), "form": form, "heading": "Workspace settings"})


@login_required
@require_safe
def workspace_open(request, space):
    record = _owned(request, space)
    query = request.GET.get("q", "").strip()[:160]
    pages = _active(record)
    if query:
        pages = pages.filter(Q(title__icontains=query) | Q(body__icontains=query))
    else:
        pages = pages.filter(parent__isnull=True)
    context = _context(request, record)
    from django.core.paginator import Paginator
    context.update(result=Paginator(pages, 25).get_page(request.GET.get("page")), query=query)
    return render(request, "workspaces/workspace.html", context)


@login_required
def page_add(request, space):
    record = _owned(request, space)
    parent = None
    parent_id = request.GET.get("parent")
    if parent_id:
        from uuid import UUID
        try:
            parent_id = UUID(parent_id)
        except ValueError as exc:
            raise Http404 from exc
        parent = get_object_or_404(_active(record), pk=parent_id)
        if len(_lineage(parent)) >= 31:
            return render(request, "workspaces/limit.html", _context(request, record), status=400)
    form = PageForm(_form_data(request))
    if form.is_valid():
        with transaction.atomic():
            Workspace.objects.select_for_update().get(pk=record.pk)
            if parent_id:
                parent = get_object_or_404(_active(record), pk=parent_id)
                _lineage(parent)
            item = form.save(commit=False)
            item.workspace, item.parent = record, parent
            item.save()
        return redirect("page", space, item.pk)
    return render(request, "workspaces/form.html", {**_context(request, record), "form": form,
        "heading": "New subpage" if parent else "New page"})


@login_required
def page_open(request, space, page):
    record = _owned(request, space)
    if request.method == "POST":
        with transaction.atomic():
            Workspace.objects.select_for_update().get(pk=record.pk)
            item = get_object_or_404(_active(record), pk=page)
            _lineage(item)
            form = PageForm(request.POST, instance=item)
            if form.is_valid():
                form.save()
                messages.success(request, "Page saved.")
                return redirect("page", space, page)
    else:
        item = get_object_or_404(_active(record), pk=page)
        form = PageForm(instance=item)
    ancestors = _lineage(item)
    visit = PageVisit.objects.filter(account=request.user, page=item).first()
    return render(request, "workspaces/page.html", {**_context(request, record), "item": item,
        "is_favourite": bool(visit and visit.favourite),
        "ancestors": ancestors, "form": form,
        "children": item.children.filter(workspace=record, deleted_at__isnull=True)})


@login_required
@require_POST
def page_trash(request, space, page):
    record = _owned(request, space)
    with transaction.atomic():
        Workspace.objects.select_for_update().get(pk=record.pk)
        root = get_object_or_404(_active(record), pk=page)
        if root.children.filter(workspace=record, deleted_at__isnull=True).exists():
            messages.error(request, "Move or trash the subpages before trashing this page.")
            return redirect("page", space, page)
        root.deleted_at = timezone.now()
        root.save(update_fields=("deleted_at", "updated_at"))
    return redirect("trash", space)


@login_required
@require_safe
def trash(request, space):
    record = _owned(request, space)
    from django.core.paginator import Paginator
    rows = record.pages.filter(deleted_at__isnull=False)
    return render(request, "workspaces/trash.html", {**_context(request, record),
        "result": Paginator(rows, 25).get_page(request.GET.get("page"))})


@login_required
@require_POST
def page_restore(request, space, page):
    record = _owned(request, space)
    with transaction.atomic():
        Workspace.objects.select_for_update().get(pk=record.pk)
        item = get_object_or_404(record.pages.filter(deleted_at__isnull=False), pk=page)
        if item.parent_id and item.parent.deleted_at:
            messages.error(request, "Restore the parent page first.")
            return redirect("trash", space)
        _lineage(item)
        item.deleted_at = None
        item.save(update_fields=("deleted_at", "updated_at"))
    return redirect("page", space, page)


@login_required
@require_POST
def page_visit(request, space, page):
    record = _owned(request, space)
    item = get_object_or_404(_active(record), pk=page)
    _lineage(item)
    PageVisit.objects.update_or_create(account=request.user, page=item, defaults={"last_seen": timezone.now()})
    return redirect("page", space, page)


@login_required
@require_POST
def page_favourite(request, space, page):
    record = _owned(request, space)
    item = get_object_or_404(_active(record), pk=page)
    _lineage(item)
    desired = request.POST.get("favourite")
    if desired not in {"0", "1"}:
        from django.http import HttpResponseBadRequest
        return HttpResponseBadRequest("Invalid favourite state.")
    PageVisit.objects.update_or_create(account=request.user, page=item, defaults={"favourite": desired == "1"})
    return redirect("page", space, page)


@login_required
def page_move(request, space, page):
    record = _owned(request, space)
    with transaction.atomic():
        if request.method == "POST":
            Workspace.objects.select_for_update().get(pk=record.pk)
        item = get_object_or_404(_active(record), pk=page)
        _lineage(item)
        form = MoveForm(_active(record).exclude(pk=page), _form_data(request), initial={"parent": item.parent_id})
        if form.is_valid():
            target = form.cleaned_data["parent"]
            ancestors = [*(_lineage(target) if target else []), *([target] if target else [])]
            if item.pk in {p.pk for p in ancestors}:
                form.add_error("parent", "A page cannot be moved under one of its descendants.")
            else:
                edges = {}
                for child, parent in record.pages.values_list("pk", "parent_id"):
                    edges.setdefault(parent, []).append(child)
                frontier, depth = [item.pk], 0
                while frontier:
                    frontier = [child for p in frontier for child in edges.get(p, [])]
                    if frontier:
                        depth += 1
                if len(ancestors) + depth > 31:
                    form.add_error("parent", "This move would exceed the nesting limit.")
                else:
                    item.parent = target
                    item.save(update_fields=("parent", "updated_at"))
                    messages.success(request, "Page moved.")
                    return redirect("page", space, page)
    return render(request, "workspaces/form.html", {**_context(request, record), "form": form,
        "heading": f"Move {item.title}"})
