from django.contrib import admin
from django.urls import path, include
from app_recette.views import prediction_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', prediction_view, name='home'),
    path('api/', include('app_recette.urls')),
]