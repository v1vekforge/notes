from django.contrib.auth import views as auth
from django.urls import include, path
from workspaces.forms import LoginForm

urlpatterns = [
    path("account/login/", auth.LoginView.as_view(template_name="workspaces/login.html", authentication_form=LoginForm), name="login"),
    path("account/logout/", auth.LogoutView.as_view(), name="logout"),
    path("", include("workspaces.urls")),
]
