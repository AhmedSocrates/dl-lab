from django.contrib import admin
from .models import Category, Concept

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug", "color"]
    prepopulated_fields = {"slug": ["name"]}

@admin.register(Concept)
class ConceptAdmin(admin.ModelAdmin):
    list_display = ["title", "slug", "category", "difficulty", "is_published"]
    list_filter = ["category", "is_published"]
    search_fields = ["title"]
    prepopulated_fields = {"slug": ["title"]}
