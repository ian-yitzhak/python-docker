"""URL config for the Docker example."""
from django.http import HttpResponse
from django.contrib import admin
from django.urls import path


def health_check(request):
    """Simple landing page to verify the container is serving requests."""
    return HttpResponse("Hello from the Dockerized Django example!", content_type="text/plain")


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", health_check),
]
