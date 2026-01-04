from django.db import models
from django.contrib.auth.models import User
class TaskQuerySet(models.QuerySet):
    def for_user(self, user):
        return self.filter(user=user)

    def search(self, q):
        if q:
            return self.filter(title__icontains=q)
        return self

    def status(self, status):
        if status == "done":
            return self.filter(is_done=True)
        if status == "undone":
            return self.filter(is_done=False)
        return self

    def sort(self, sort):
        if sort == "oldest":
            return self.order_by("id")
        return self.order_by("-id")


class Task(models.Model):
    title = models.CharField(max_length=100,db_index=True)
    is_done = models.BooleanField(default=False)
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="tasks"
    )
    objects = TaskQuerySet.as_manager()

    class Meta:
        indexes = [
            models.Index(fields=["user", "is_done", "-id"]),
        ]

    def __str__(self):
        return self.title
