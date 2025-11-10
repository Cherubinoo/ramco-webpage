"""
Add sample announcements to the database
"""

import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rit_website.settings')
django.setup()

from core.models import Announcement

# Create sample announcements
announcements_data = [
    {
        'title': 'Admissions Open for Academic Year 2025-2026',
        'content': 'Applications are now open for B.E./B.Tech programs in all departments. Visit the admissions office or apply online through our portal.',
        'is_important': True,
        'is_active': True,
        'order': 1
    },
    {
        'title': 'Annual Technical Symposium - TechFest 2025',
        'content': 'Join us for the biggest technical event of the year! Register now for various competitions, workshops, and guest lectures.',
        'is_important': False,
        'is_active': True,
        'order': 2
    },
    {
        'title': 'Placement Drive - Top Companies Visiting Campus',
        'content': 'Leading companies including TCS, Infosys, Wipro, and Cognizant will be conducting campus recruitment. Eligible students should register immediately.',
        'is_important': True,
        'is_active': True,
        'order': 3
    },
    {
        'title': 'Workshop on Artificial Intelligence and Machine Learning',
        'content': 'A 5-day hands-on workshop on AI/ML will be conducted by industry experts. Limited seats available. Register at the CSE department.',
        'is_important': False,
        'is_active': True,
        'order': 4
    },
    {
        'title': 'Sports Day 2025 - Registration Open',
        'content': 'Annual sports day will be held next month. Students can register for various indoor and outdoor sports events at the sports office.',
        'is_important': False,
        'is_active': True,
        'order': 5
    }
]

print("\n" + "="*50)
print("Adding Sample Announcements")
print("="*50 + "\n")

for ann_data in announcements_data:
    announcement, created = Announcement.objects.get_or_create(
        title=ann_data['title'],
        defaults=ann_data
    )
    if created:
        print(f"✓ Created: {announcement.title}")
    else:
        print(f"• Already exists: {announcement.title}")

print("\n" + "="*50)
print(f"Total Announcements: {Announcement.objects.count()}")
print("="*50 + "\n")
print("Refresh your browser to see the announcements!")
print("\n")
