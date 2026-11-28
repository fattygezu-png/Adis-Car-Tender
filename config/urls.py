from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static
from django.views.static import serve

admin.site.site_header = "Addis Car Tender Administration"
admin.site.site_title = "Addis Car Tender Admin Portal"
admin.site.index_title = "Welcome to Addis Car Tender Management"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('tenders.urls')), # keeping your existing app URLs intact
    path('accounts/', include('accounts.urls')),
]

# Serve media files properly in both development and Render production
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
else:
    urlpatterns += [
        re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
    ]