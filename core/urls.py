from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    # Homepage
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('announcements/', views.announcements_list, name='announcements_list'),
    
    # Departments
    path('departments/', views.departments_list, name='departments_list'),
    path('departments/<slug:slug>/', views.department_detail, name='department_detail'),
    path('departments/<slug:slug>/faculty/', views.faculty_list, name='faculty_list'),
    path('departments/<slug:slug>/achievements/', views.department_achievements, name='department_achievements'),
    
    # Clubs
    path('departments/<slug:dept_slug>/clubs/<int:club_id>/', views.club_detail, name='club_detail'),
    
    # Achievements
    path('achievements/', views.achievements_list, name='achievements_list'),
    
    # Professional Societies
    path('professional-societies/', views.professional_societies, name='professional_societies'),
    path('professional-societies/<slug:slug>/', views.society_detail, name='society_detail'),
    
    # Placements
    path('placements/', views.placements, name='placements'),
    
    # Infrastructure
    path('infrastructure/', views.infrastructure, name='infrastructure'),
    path('infrastructure/<slug:slug>/', views.infrastructure_detail, name='infrastructure_detail'),
    
    # Alumni
    path('alumni/', views.alumni, name='alumni'),
    
    # News & Events
    path('news-events/', views.news_events, name='news_events'),
    path('news-events/<slug:slug>/', views.news_detail, name='news_detail'),
    
    # Contact
    path('contact/', views.contact, name='contact'),
]
