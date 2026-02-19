from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.core.paginator import Paginator
from .models import IssueReport, IssueComment, IssueCategory
from .forms import IssueReportForm, IssueCommentForm, IssueFilterForm
from .utils import categorize_issue, assign_issue_to_department, get_issue_statistics
from accounts.models import UserProfile


@login_required
def dashboard(request):
    stats = get_issue_statistics()
    user_profile = UserProfile.objects.get(user=request.user)
    
    # Get user's recent issues
    recent_issues = IssueReport.objects.filter(reporter=request.user).order_by('-created_at')[:5]
    
    context = {
        'stats': stats,
        'user_profile': user_profile,
        'recent_issues': recent_issues,
    }
    return render(request, 'reports/dashboard.html', context)


@login_required
def report_issue(request):
    """Create a new issue report."""
    if request.method == 'POST':
        form = IssueReportForm(request.POST, request.FILES)
        if form.is_valid():
            issue = form.save(commit=False)
            issue.reporter = request.user
            
            # Auto-categorize if needed
            if not issue.category:
                issue.category = categorize_issue(issue.title, issue.description)
            
            issue.save()
            
            # Try to auto-assign to department
            assign_issue_to_department(issue)
            
            messages.success(request, 'Issue reported successfully!')
            return redirect('reports:issue_detail', pk=issue.pk)
    else:
        form = IssueReportForm()
    
    context = {'form': form}
    return render(request, 'reports/report_issue.html', context)


def issue_list(request):
    """List all issues with filtering and search."""
    issues = IssueReport.objects.all()
    form = IssueFilterForm(request.GET or None)
    
    if form.is_valid():
        if form.cleaned_data.get('status'):
            issues = issues.filter(status=form.cleaned_data['status'])
        
        if form.cleaned_data.get('priority'):
            issues = issues.filter(priority=form.cleaned_data['priority'])
        
        if form.cleaned_data.get('category'):
            issues = issues.filter(category=form.cleaned_data['category'])
        
        if form.cleaned_data.get('search'):
            search_query = form.cleaned_data['search']
            issues = issues.filter(
                Q(title__icontains=search_query) |
                Q(description__icontains=search_query) |
                Q(location__icontains=search_query)
            )
    
    # Pagination
    paginator = Paginator(issues, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'form': form,
        'issues': page_obj.object_list,
    }
    return render(request, 'reports/issue_list.html', context)


def issue_detail(request, pk):
    """Show detailed view of an issue."""
    issue = get_object_or_404(IssueReport, pk=pk)
    comments = issue.comments.all()
    
    if request.method == 'POST' and request.user.is_authenticated:
        form = IssueCommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.issue = issue
            comment.author = request.user
            comment.save()
            messages.success(request, 'Comment added successfully!')
            return redirect('reports:issue_detail', pk=pk)
    else:
        form = IssueCommentForm()
    
    context = {
        'issue': issue,
        'comments': comments,
        'form': form,
        'can_edit': request.user == issue.reporter or request.user.is_staff,
    }
    return render(request, 'reports/issue_detail.html', context)


@login_required
def edit_issue(request, pk):
    """Edit an issue (only by reporter or admin)."""
    issue = get_object_or_404(IssueReport, pk=pk)
    
    if request.user != issue.reporter and not request.user.is_staff:
        messages.error(request, 'You are not allowed to edit this issue.')
        return redirect('reports:issue_detail', pk=pk)
    
    if request.method == 'POST':
        form = IssueReportForm(request.POST, request.FILES, instance=issue)
        if form.is_valid():
            form.save()
            messages.success(request, 'Issue updated successfully!')
            return redirect('reports:issue_detail', pk=pk)
    else:
        form = IssueReportForm(instance=issue)
    
    context = {'form': form, 'issue': issue}
    return render(request, 'reports/edit_issue.html', context)


@login_required
def my_issues(request):
    """Show issues reported by current user."""
    issues = IssueReport.objects.filter(reporter=request.user).order_by('-created_at')
    
    paginator = Paginator(issues, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'issues': page_obj.object_list,
    }
    return render(request, 'reports/my_issues.html', context)
