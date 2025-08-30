from django.urls import path
from .views import SimpleFormView, CbrFormView
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path("", SimpleFormView.as_view(), name="simple-form"),
    path("comic_cbr/", CbrFormView.as_view(), name="cbr-view"),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)