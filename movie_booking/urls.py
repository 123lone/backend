from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions

schema_view = get_schema_view(
    openapi.Info(
        title="API",
        default_version='v1',
        description="API documentation for Movie Booking System",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

def home(request):
    return JsonResponse({
        "message": "Movie Booking API is running successfully 🚀",
        "useful_links": {
            "Swagger Docs": "/swagger/",
            "Redoc Docs": "/redoc/",
            "Movies": "/movies/",
            "Signup": "/signup/",
            "Login": "/login/"
        }
    })

urlpatterns = [
    path('', home),  # ✅ ROOT ENDPOINT ADDED
    path('admin/', admin.site.urls),
    path('', include('booking.urls')),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='redoc-ui'),
]
