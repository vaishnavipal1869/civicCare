from django.db import models
from django.contrib.auth.models import User


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    category = models.OneToOneField(
        'reports.IssueCategory',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='department'
    )
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    manager = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='managed_department'
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    
    def get_assigned_issues_count(self):
        return self.assigned_issues.filter(status='open').count()
    
    class Meta:
        ordering = ['name']


class DepartmentMember(models.Model):
    ROLE_CHOICES = [
        ('manager', 'Manager'),
        ('officer', 'Officer'),
        ('staff', 'Staff'),
    ]
    
    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE,
        related_name='members'
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    joined_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.department.name}"
    
    class Meta:
        unique_together = ('department', 'user')
        ordering = ['department', '-joined_at']
