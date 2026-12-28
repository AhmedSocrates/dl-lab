from django.contrib import admin
from .models import Category, Concept,ConceptPrerequisite, LearningPath, PathStep

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug", "color"]
    prepopulated_fields = {"slug": ["name"]}

class PrerequisiteInline(admin.TabularInline): 
    model = ConceptPrerequisite
    fk_name = "concept"
    extra = 1

@admin.register(Concept)
class ConceptAdmin(admin.ModelAdmin):
    list_display = ["title", "slug", "category", "difficulty", "is_published"]
    list_filter = ["category", "is_published"]
    search_fields = ["title"]
    prepopulated_fields = {"slug": ["title"]}
    inlines = [PrerequisiteInline]

class PathStepInline(admin.TabularInline):
    model = PathStep
    extra = 1

@admin.register(LearningPath)
class LearningPathAdmin(admin.ModelAdmin):
    list_display = ["title", "is_published"]
    prepopulated_fields = {"slug": ["title"]}
    inlines = [PathStepInline]