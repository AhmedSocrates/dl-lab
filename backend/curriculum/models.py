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

    class Meta: 
        ordering = ['title']

    def __str__(self):
        return self.title
    
