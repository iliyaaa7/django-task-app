from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Task
class TaskListViewTest(TestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(username="u1", password="123")
        self.user2 = User.objects.create_user(username="u2", password="123")

        Task.objects.create(title="task u1", user=self.user1)
        Task.objects.create(title="task u2", user=self.user2)

    def test_user_sees_only_own_tasks(self):
        self.client.login(username="u1", password="123")
        response = self.client.get(reverse("task_list"))

        self.assertContains(response, "task u1")
        self.assertNotContains(response, "task u2")

class TaskDeletePermissionTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="u", password="123")
        self.task = Task.objects.create(title="task", user=self.user)

    def test_delete_without_permission_forbidden(self):
        self.client.login(username="u", password="123")
        url = reverse("delete_task", args=[self.task.id])
        response = self.client.post(url)

        self.assertEqual(response.status_code, 403)
class TaskSearchTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="u", password="123")
        Task.objects.create(title="learn django", user=self.user)
        Task.objects.create(title="buy milk", user=self.user)

    def test_search(self):
        self.client.login(username="u", password="123")
        response = self.client.get(reverse("task_list"), {"q": "django"})

        self.assertContains(response, "learn django")
        self.assertNotContains(response, "buy milk")

# Create your tests here.
