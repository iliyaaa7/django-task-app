from django.urls import path
from .views import (
    TaskListView,
    TaskCreateView,
    TaskUpdateView,
    TaskDeleteView,
)

urlpatterns = [
    path("tasks/", TaskListView.as_view(), name="task_list"),
    path("tasks/add/", TaskCreateView.as_view(), name="add_task"),
    path("tasks/<int:pk>/edit/", TaskUpdateView.as_view(), name="edit_task"),
    path("tasks/<int:pk>/delete/", TaskDeleteView.as_view(), name="delete_task"),
]
