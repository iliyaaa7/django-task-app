from django.views.generic import ListView,CreateView,UpdateView,DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Task
from .forms import TaskForm
from django.urls import reverse_lazy
from django.contrib.auth.mixins import PermissionRequiredMixin





class TaskListView(LoginRequiredMixin, ListView):
    model = Task
    template_name = "task_list.html"
    paginate_by = 5
    context_object_name = "page_obj"

    def get_queryset(self):
        q = self.request.GET.get("q")
        status = self.request.GET.get("status")
        sort = self.request.GET.get("sort")

        return (
            Task.objects
            .for_user(self.request.user)
            .search(q)
            .status(status)
            .sort(sort)
        )

class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    form_class = TaskForm
    template_name = "task_form.html"
    success_url = reverse_lazy("task_list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class TaskUpdateView(LoginRequiredMixin,PermissionRequiredMixin, UpdateView):
    model = Task
    form_class = TaskForm
    template_name = "task_form.html"
    permission_required = "core.change_task"
    success_url = reverse_lazy("task_list")

    def get_queryset(self):
        return Task.objects.for_user(self.request.user)


class TaskDeleteView(LoginRequiredMixin,PermissionRequiredMixin, DeleteView):
    model = Task
    permission_required = "core.delete_task"
    success_url = reverse_lazy("task_list")

    def get_queryset(self):
        return Task.objects.for_user(self.request.user)