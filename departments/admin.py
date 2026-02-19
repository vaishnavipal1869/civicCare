from django.contrib import admin
from .models import Department, DepartmentMember


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'email', 'manager', 'is_active')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'email', 'manager__username')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(DepartmentMember)
class DepartmentMemberAdmin(admin.ModelAdmin):
    list_display = ('user', 'department', 'role', 'joined_at')
    list_filter = ('department', 'role', 'joined_at')
    search_fields = ('user__username', 'department__name')
