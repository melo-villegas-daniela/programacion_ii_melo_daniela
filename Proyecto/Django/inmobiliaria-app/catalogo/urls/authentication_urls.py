from django.urls import path
from catalogo.views.authentication_views import InmobiliariaLoginView, InmobiliariaLogoutView

urlpatterns = [
    path('login/', InmobiliariaLoginView.as_view(), name='login'),
    path('logout/', InmobiliariaLogoutView.as_view(), name='logout'),
]