from django.contrib.auth.views import LoginView,LogoutView

class InmobiliariaLoginView(LoginView):
    template_name = 'catalogo/authentication/login.html'
    redirect_authenticated_user = True

class InmobiliariaLogoutView(LogoutView):
    template_name = 'catalogo/authentication/logout.html'
    next_page = 'login'