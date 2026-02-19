from django.contrib import admin
from .models import IssueReport, IssueCategory, IssueComment


@admin.register(IssueCategory)
class IssueCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon')
    search_fields = ('name',)


@admin.register(IssueReport)
class IssueReportAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'priority', 'category', 'reporter', 'created_at')
    list_filter = ('status', 'priority', 'category', 'created_at')
    search_fields = ('title', 'description', 'location', 'reporter__username')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Issue Information', {
            'fields': ('title', 'description', 'category', 'status', 'priority')
        }),
        ('Location & Media', {
            'fields': ('location', 'latitude', 'longitude', 'image')
        }),
        ('Assignment', {
            'fields': ('reporter', 'assigned_to')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'resolved_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(IssueComment)
class IssueCommentAdmin(admin.ModelAdmin):
    list_display = ('author', 'issue', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('author__username', 'issue__title', 'text')
    readonly_fields = ('created_at', 'updated_at')
