from django.urls import path, include
from rest_framework.routers import DefaultRouter
from List_API.views import TaskViewSet  
from django.contrib import admin
from .router import router  



router = DefaultRouter()
router.register(r'tasks', TaskViewSet, basename='tasks')


urlpatterns = [
    path('admin/', admin.site.urls),
    path( '', include(router.urls)),
]