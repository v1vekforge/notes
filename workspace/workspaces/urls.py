from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("account/register/", views.register, name="register"),
    path("spaces/new/", views.workspace_add, name="workspace_add"),
    path("spaces/<uuid:space>/", views.workspace_open, name="workspace"),
    path("spaces/<uuid:space>/settings/", views.workspace_edit, name="workspace_edit"),
    path("spaces/<uuid:space>/trash/", views.trash, name="trash"),
    path("spaces/<uuid:space>/pages/new/", views.page_add, name="page_add"),
    path("spaces/<uuid:space>/pages/<uuid:page>/", views.page_open, name="page"),
    path("spaces/<uuid:space>/pages/<uuid:page>/move/", views.page_move, name="page_move"),
    path("spaces/<uuid:space>/pages/<uuid:page>/visit/", views.page_visit, name="page_visit"),
    path("spaces/<uuid:space>/pages/<uuid:page>/favourite/", views.page_favourite, name="page_favourite"),
    path("spaces/<uuid:space>/pages/<uuid:page>/trash/", views.page_trash, name="page_trash"),
    path("spaces/<uuid:space>/pages/<uuid:page>/restore/", views.page_restore, name="page_restore"),
]
