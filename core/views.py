from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from .models import (
    Homepage, HomeCard, Announcement, Department, Faculty, Achievement,
    ProfessionalSociety, PlacementRecord, Recruiter,
    Infrastructure, AlumniStory, NewsEvent, ContactInfo,
    DepartmentClub, ClubEvent
)


def home(request):
    """Homepage view"""
    homepage = Homepage.objects.first()
    cards = HomeCard.objects.filter(is_active=True)
    news_events = NewsEvent.objects.filter(is_featured=True)[:6]
    departments = Department.objects.all()[:6]
    announcements = Announcement.objects.filter(is_active=True).order_by('-is_important', '-date')[:6]
    
    context = {
        'homepage': homepage,
        'cards': cards,
        'news_events': news_events,
        'departments': departments,
        'announcements': announcements,
    }
    return render(request, 'home.html', context)


def about(request):
    """About page"""
    homepage = Homepage.objects.first()
    context = {'homepage': homepage}
    return render(request, 'about.html', context)


def announcements_list(request):
    """Full announcements list page"""
    announcements = Announcement.objects.filter(is_active=True).order_by('-is_important', '-date')
    context = {'announcements': announcements}
    return render(request, 'announcements.html', context)


def departments_list(request):
    """List all departments"""
    departments = Department.objects.all()
    context = {'departments': departments}
    return render(request, 'departments/list.html', context)


def department_detail(request, slug):
    """Department detail page"""
    department = get_object_or_404(Department, slug=slug)
    faculty = department.faculty.all()
    labs = department.labs.all()
    courses = department.courses.all()
    achievements = department.achievements.all()[:10]
    clubs = department.clubs.all()
    
    context = {
        'department': department,
        'faculty': faculty,
        'labs': labs,
        'courses': courses,
        'achievements': achievements,
        'clubs': clubs,
    }
    return render(request, 'departments/detail.html', context)


def faculty_list(request, slug):
    """Faculty list for a department"""
    department = get_object_or_404(Department, slug=slug)
    faculty = department.faculty.all()
    
    context = {
        'department': department,
        'faculty': faculty,
    }
    return render(request, 'departments/faculty.html', context)


def achievements_list(request):
    """All achievements"""
    achievements = Achievement.objects.all()
    context = {'achievements': achievements}
    return render(request, 'achievements.html', context)


def department_achievements(request, slug):
    """Department achievements"""
    department = get_object_or_404(Department, slug=slug)
    achievements = department.achievements.all()
    
    context = {
        'department': department,
        'achievements': achievements,
    }
    return render(request, 'departments/achievements.html', context)


def professional_societies(request):
    """List all professional societies"""
    societies = ProfessionalSociety.objects.all()
    context = {'societies': societies}
    return render(request, 'societies/list.html', context)


def society_detail(request, slug):
    """Professional society detail"""
    society = get_object_or_404(ProfessionalSociety, slug=slug)
    
    context = {
        'society': society,
        'objectives': society.objectives.all(),
        'benefits': society.benefits.all(),
        'committee_members': society.committee_members.all(),
        'events': society.events.all()[:10],
    }
    return render(request, 'societies/detail.html', context)


def placements(request):
    """Placement statistics"""
    records = PlacementRecord.objects.all()
    recruiters = Recruiter.objects.filter(is_featured=True)
    
    context = {
        'records': records,
        'recruiters': recruiters,
    }
    return render(request, 'placements.html', context)


def infrastructure(request):
    """Infrastructure facilities"""
    facilities = Infrastructure.objects.all()
    context = {'facilities': facilities}
    return render(request, 'infrastructure.html', context)


def infrastructure_detail(request, slug):
    """Infrastructure detail"""
    facility = get_object_or_404(Infrastructure, slug=slug)
    context = {'facility': facility}
    return render(request, 'infrastructure_detail.html', context)


def alumni(request):
    """Alumni stories"""
    stories = AlumniStory.objects.all()
    featured = stories.filter(is_featured=True)[:3]
    
    context = {
        'stories': stories,
        'featured': featured,
    }
    return render(request, 'alumni.html', context)


def news_events(request):
    """News and events"""
    news = NewsEvent.objects.all()
    context = {'news': news}
    return render(request, 'news_events.html', context)


def news_detail(request, slug):
    """News detail"""
    news = get_object_or_404(NewsEvent, slug=slug)
    related = NewsEvent.objects.filter(event_type=news.event_type).exclude(id=news.id)[:3]
    
    context = {
        'news': news,
        'related': related,
    }
    return render(request, 'news_detail.html', context)


def contact(request):
    """Contact page"""
    contact_info = ContactInfo.objects.first()
    context = {'contact_info': contact_info}
    return render(request, 'contact.html', context)


def club_detail(request, dept_slug, club_id):
    """Department club detail"""
    department = get_object_or_404(Department, slug=dept_slug)
    club = get_object_or_404(DepartmentClub, id=club_id, department=department)
    events = club.events.all()
    
    context = {
        'department': department,
        'club': club,
        'events': events,
    }
    return render(request, 'clubs/detail.html', context)
