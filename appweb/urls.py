from django.contrib import admin
from django.urls import include, path

from gestion import views as gestion_views

admin.site.site_header = "Nuevo California S.A. — Administración Operacional"
admin.site.site_title = "Nuevo California"
admin.site.index_title = "Gestión de Datos y Operaciones"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("acceso/", gestion_views.secure_login_view, name="login"),
    path("login/", gestion_views.secure_login_view),
    path("salir/", gestion_views.secure_logout_view, name="logout"),
    path("logout/", gestion_views.secure_logout_view),
    path("", include("gestion.urls")),
]

handler404 = "gestion.views.custom_404_view"
handler403 = "gestion.views.custom_403_view"
handler500 = "gestion.views.custom_500_view"
