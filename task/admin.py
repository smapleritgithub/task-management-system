from django.contrib import admin
from .models import Project, Task


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'start_date',
        'end_date'
    )


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'title',
        'project',
        'assigned_to',
        'priority',
        'status',
        'due_date'
    )

    list_filter = (
        'status',
        'priority'
    )

    search_fields = (
        'title',
        'description'
    )