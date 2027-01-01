from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator

class Category(models.Model):
    name = models.CharField(max_length = 100)
    slug = models.SlugField(unique=True)
    color = models.CharField(max_length=7, default="#3b82f6")

    class Meta: 
        ordering = ['name']
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name

class Concept(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="concepts",
    )
    summary = models.TextField(blank=True)
    content = models.TextField(blank=True)
    difficulty = models.PositiveSmallIntegerField(
        default=1, 
        validators=[MinValueValidator(1), MaxValueValidator(5)],
    )
    estimated_minutes = models.PositiveIntegerField(default=10)
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    prerequisites = models.ManyToManyField(
        "self", 
        through="ConceptPrerequisite",
        through_fields=("concept", "prerequisite"),
        symmetrical=False,
        related_name="unlocks",
        blank=True,
    )

    class Meta: 
        ordering = ['title']

    def __str__(self):
        return self.title
    
class ConceptPrerequisite(models.Model):
    concept = models.ForeignKey(
        Concept,
        on_delete=models.CASCADE,
        related_name="prerequisite_links",
    )
    prerequisite = models.ForeignKey(
        Concept,
        on_delete=models.CASCADE,
        related_name="unlocks_links",
    )
    is_required = models.BooleanField(default=True)

    class Meta: 
        constraints = [
            models.UniqueConstraint(
                fields=["concept", "prerequisite"], 
                name="unique_concept_prerequisite"
            ),
            models.CheckConstraint(
                condition = ~models.Q(concept=models.F("prerequisite")),
                name="concept_not_own_prerequisite"
            ),
        ]

    def __str__(self):
        return f"{self.concept} needs {self.prerequisite} "

class LearningPath(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    is_published = models.BooleanField(default=False)

    class Meta:
        ordering = ["title"]
    
    def __str__(self):
        return self.title 
    
class PathStep(models.Model):
    path = models.ForeignKey(
        LearningPath,
        on_delete=models.CASCADE,
        related_name="steps",
    )
    concept = models.ForeignKey(
        Concept,
        on_delete=models.PROTECT,
        related_name="path_steps",
    )
    order = models.PositiveIntegerField()

    class Meta:
        ordering = ["path", "order"]
        constraints = [
            models.UniqueConstraint(
                fields=["path","order"],
                name="unique_path_order",
            ), 
            models.UniqueConstraint(
                fields=["path", "concept"],
                name="unique_path_concept",
            ),
        ]
    def __str__(self):
        return f"{self.path} - step {self.order}: {self.concept}"

