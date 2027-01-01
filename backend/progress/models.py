from django.conf import settings 
from django.db import models

from curriculum.models import Concept, LearningPath

class UserConceptProgress(models.Model):
    class Status(models.TextChoices):
        LEARNING = "learning", "Learning"
        MASTERED = "mastered", "Mastered"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="concept_progress",
    )
    concept = models.ForeignKey(
        Concept,
        on_delete=models.CASCADE,
        related_name="user_progress",
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.LEARNING,
    )
    started_at = models.DateTimeField(auto_now_add = True)
    mastered_at = models.DateTimeField(null=True, blank=True)

    class Meta: 
        verbose_name_plural = "user concept progress"
        constraints = [
            models.UniqueConstraint(
                fields=["user", "concept"],
                name="unique_user_concept",
            ),
        ]
    def __str__(self):
        return f"{self.user} - {self.concept}: {self.status}"

class PathEnrollment(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="enrollments",
    )
    path = models.ForeignKey(
        LearningPath,
        on_delete=models.CASCADE,
        related_name="enrollments",
    )
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "path"],
                name="unique_user_path",
            )
        ]
    def __str__(self):
        return f"{self.user} joined {self.path}"