from django.contrib.auth import views as auth
from django.urls import include, path, reverse_lazy
from workspaces.forms import LoginForm
from workspaces import account_views as accounts
from django.views.generic import TemplateView

urlpatterns = [
    path("account/login/", auth.LoginView.as_view(template_name="workspaces/login.html", authentication_form=LoginForm), name="login"),
    path("account/logout/", auth.LogoutView.as_view(), name="logout"),
    path("account/password/", auth.PasswordChangeView.as_view(
        template_name="workspaces/password_change.html", success_url=reverse_lazy("password_change_done")),
        name="password_change"),
    path("account/password/done/", auth.PasswordChangeDoneView.as_view(
        template_name="workspaces/password_change_done.html"), name="password_change_done"),
    path("account/verify/", accounts.verification_pending, name="verification_pending"),
    path("account/verify/resend/", accounts.verification_resend, name="verification_resend"),
    path("account/verify/<str:uid>/<str:token>/", accounts.verification_confirm, name="verification_confirm"),
    path("account/recover/", accounts.RecoveryRequest.as_view(), name="password_reset"),
    path("account/recover/sent/", TemplateView.as_view(template_name="workspaces/recovery_sent.html"), name="password_reset_done"),
    path("account/recover/complete/", TemplateView.as_view(template_name="workspaces/recovery_complete.html"), name="password_reset_complete"),
    path("account/recover/<str:uidb64>/<str:token>/", accounts.RecoveryConfirm.as_view(), name="password_reset_confirm"),
    path("", include("workspaces.urls")),
]
