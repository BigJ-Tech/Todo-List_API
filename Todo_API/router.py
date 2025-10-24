from rest_framework.routers import DefaultRouter
from List_API.views import TaskViewSet


router = DefaultRouter()
router.register(r'tasks', TaskViewSet, basename='task')
