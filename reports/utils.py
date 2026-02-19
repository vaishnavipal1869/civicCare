from .models import IssueReport, IssueCategory
from departments.models import Department


def categorize_issue(title, description):
    """
    Automatically categorize an issue based on keywords in title and description.
    Returns the most appropriate category.
    """
    keywords = {
        'Road': ['pothole', 'broken road', 'cracked', 'street', 'pavement', 'asphalt'],
        'Water': ['water', 'leak', 'pipe', 'supply', 'contaminated', 'drainage'],
        'Electricity': ['light', 'power', 'outage', 'electricity', 'streetlight', 'cable'],
        'Waste': ['garbage', 'trash', 'waste', 'litter', 'dumping', 'pollution'],
        'Traffic': ['traffic', 'accident', 'signal', 'congestion', 'parking'],
        'Public Safety': ['theft', 'crime', 'security', 'assault', 'vandalism'],
        'Parks': ['park', 'garden', 'tree', 'maintenance', 'playground'],
    }
    
    text = f"{title} {description}".lower()
    
    for category_name, kws in keywords.items():
        for keyword in kws:
            if keyword in text:
                try:
                    return IssueCategory.objects.get(name=category_name)
                except IssueCategory.DoesNotExist:
                    continue
    
    # Return default category if no match found
    try:
        return IssueCategory.objects.get(name='Other')
    except IssueCategory.DoesNotExist:
        return None


def assign_issue_to_department(issue):
    """
    Automatically assign issue to appropriate department based on category.
    """
    if issue.category:
        try:
            department = Department.objects.get(category=issue.category)
            issue.assigned_to = department
            issue.save()
            return True
        except Department.DoesNotExist:
            return False
    return False


def get_issue_statistics():
    """
    Get overall statistics about issues.
    """
    stats = {
        'total_issues': IssueReport.objects.count(),
        'open_issues': IssueReport.objects.filter(status='open').count(),
        'in_progress': IssueReport.objects.filter(status='in_progress').count(),
        'resolved': IssueReport.objects.filter(status='resolved').count(),
        'critical': IssueReport.objects.filter(priority='critical').count(),
    }
    return stats


def get_category_counts():
    """
    Get issue counts by category.
    """
    categories = IssueCategory.objects.all()
    return {
        cat.name: IssueReport.objects.filter(category=cat).count()
        for cat in categories
    }
