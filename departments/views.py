from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Department, DepartmentMember
from reports.models import IssueReport


def department_list(request):
    """List all departments."""
    departments = Department.objects.filter(is_active=True)
    
    context = {
        'departments': departments,
    }
    return render(request, 'departments/department_list.html', context)


def department_detail(request, pk):
    """Show detailed view of a department."""
    department = get_object_or_404(Department, pk=pk, is_active=True)
    members = department.members.all()
    assigned_issues = department.assigned_issues.filter(status='open')[:5]
    
    context = {
        'department': department,
        'members': members,
        'assigned_issues': assigned_issues,
    }
    return render(request, 'departments/department_detail.html', context)


@login_required
def department_dashboard(request, pk):
    """Dashboard for department members to view assigned issues."""
    department = get_object_or_404(Department, pk=pk)
    
    # Check if user is member of this department
    is_member = DepartmentMember.objects.filter(
        department=department,
        user=request.user
    ).exists()
    
    if not is_member and not request.user.is_staff:
        return render(request, 'departments/access_denied.html')
    
    assigned_issues = department.assigned_issues.all()
    open_issues = assigned_issues.filter(status='open').count()
    resolved_issues = assigned_issues.filter(status='resolved').count()
    
    context = {
        'department': department,
        'assigned_issues': assigned_issues[:10],
        'open_issues': open_issues,
        'resolved_issues': resolved_issues,
        'is_member': is_member,
    }
    return render(request, 'departments/department_dashboard.html', context)
