from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView

urlpatterns = [
    path("admin/", admin.site.urls),
    # path("", include("config.urls.web")),
    # path("api/", include("config.urls.api")),
    #
    # URL sementara untuk verifikasi integrasi frontend.
    # Hapus atau ganti dengan routing app yang sebenarnya setelah verifikasi berhasil.
    path("", TemplateView.as_view(template_name="index.html"), name="home"),
]


# Melayani file media saat development lokal.
# Di production, tugas ini diambil alih oleh Nginx.
# if settings.DEBUG:
#     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

#     from apps.core.views import custom_403, custom_404, custom_500
#     from debug_toolbar.toolbar import debug_toolbar_urls

#     urlpatterns += [
#         path("test-404/", custom_404, {"exception": Exception("Test 404")}),
#         path("test-500/", custom_500),
#         path("test-403/", custom_403, {"exception": Exception("Test 403")}),
#     ] + debug_toolbar_urls()

# Aktifkan error handler setelah selesai:
# handler404 = "apps.core.views.custom_404"
# handler500 = "apps.core.views.custom_500"
# handler403 = "apps.core.views.custom_403"
