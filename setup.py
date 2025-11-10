"""
Setup script to initialize the RIT website with sample data
Run this after migrations to populate the database with initial content
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'rit_website.settings')
django.setup()

from core.models import (
    Homepage, HomeCard, Department, ContactInfo
)

def create_homepage():
    """Create homepage content"""
    homepage, created = Homepage.objects.get_or_create(
        id=1,
        defaults={
            'institute_name': 'Ramco Institute of Technology',
            'hero_title': 'Welcome to Ramco Institute of Technology',
            'hero_subtitle': 'Excellence in Engineering Education',
            'vision_heading': 'Vision',
            'vision_text': 'To evolve as an Institute of international repute in Engineering and Technology, producing globally competent professionals with ethical values and social commitment.',
            'mission_heading': 'Mission',
            'mission_intro': 'To accomplish its unique vision, the Institute has set the following mission:',
            'mission_point_1': 'To offer higher education in Engineering and Technology at undergraduate and postgraduate levels with state-of-the-art infrastructure and facilities.',
            'mission_point_2': 'To equip the students with up-to-date knowledge and skills through innovative teaching-learning methodologies and industry-academia collaboration.',
            'mission_point_3': 'To constantly motivate and involve faculty and students in research, consultancy, and entrepreneurship activities for the benefit of society.',
            'about_heading': 'About Ramco Institute of Technology',
            'about_paragraph_1': 'Ramco Institute of Technology is founded by Shri P.A.C. Ramasamy Raja, the founder Chairman of Ramco Group. The institute is approved by AICTE and affiliated to Anna University, Chennai. RIT offers undergraduate and postgraduate programs in various engineering disciplines.',
            'about_paragraph_2': 'Being part of the Ramco Group, the institute benefits from strong industry connections and provides excellent placement opportunities. With state-of-the-art infrastructure, experienced faculty, and a commitment to excellence, RIT has established itself as a premier engineering institution in Tamil Nadu.',
        }
    )
    if created:
        print("✓ Homepage content created")
    else:
        print("✓ Homepage content already exists")

def create_home_cards():
    """Create homepage cards"""
    cards_data = [
        {
            'title': 'Awards',
            'subtitle': 'Achievements',
            'link_text': 'Click Here',
            'link_url': '/achievements/',
            'icon': 'fa-trophy',
            'order': 1
        },
        {
            'title': 'Professional Societies',
            'subtitle': '',
            'link_text': 'Click Here',
            'link_url': '/professional-societies/',
            'icon': 'fa-users',
            'order': 2
        },
        {
            'title': 'Placement Statistics',
            'subtitle': '',
            'link_text': 'Click Here',
            'link_url': '/placements/',
            'icon': 'fa-briefcase',
            'order': 3
        },
    ]
    
    for card_data in cards_data:
        card, created = HomeCard.objects.get_or_create(
            title=card_data['title'],
            defaults=card_data
        )
        if created:
            print(f"✓ Created card: {card.title}")

def create_departments():
    """Create sample departments"""
    departments_data = [
        {
            'name': 'Computer Science & Engineering',
            'short_name': 'CSE',
            'hod_name': 'Dr. K. Karthikeyan',
            'vision': 'To be a center of excellence in Computer Science and Engineering, producing globally competent professionals.',
            'mission_1': 'To produce industry-ready engineers with strong fundamentals in computer science.',
            'mission_2': 'To promote research and innovation in emerging areas of computing.',
            'mission_3': 'To develop ethical and socially responsible computing professionals.',
            'program_name': 'B.E. Computer Science & Engineering',
            'intake': 120,
            'is_nba_accredited': True,
            'established_year': 2000,
            'description': 'The CSE department offers cutting-edge education in software development, artificial intelligence, data science, and more.'
        },
        {
            'name': 'Information Technology',
            'short_name': 'IT',
            'hod_name': 'Dr. S. Rajakarunakaran',
            'vision': 'To emerge as a leading department in Information Technology education and research.',
            'mission_1': 'To provide quality education in IT with emphasis on practical skills.',
            'mission_2': 'To foster innovation and entrepreneurship among students.',
            'mission_3': 'To collaborate with industry for mutual growth.',
            'program_name': 'B.E. Information Technology',
            'intake': 60,
            'established_year': 2005,
            'description': 'The IT department focuses on web technologies, mobile computing, cloud computing, and cybersecurity.'
        },
        {
            'name': 'Electronics & Communication Engineering',
            'short_name': 'ECE',
            'hod_name': 'Dr. M. Senthilkumar',
            'vision': 'To be recognized as a premier department in Electronics and Communication Engineering.',
            'mission_1': 'To provide excellent education in electronics and communication systems.',
            'mission_2': 'To encourage research in VLSI, embedded systems, and communication technologies.',
            'mission_3': 'To develop professionals capable of solving real-world problems.',
            'program_name': 'B.E. Electronics & Communication Engineering',
            'intake': 120,
            'is_nba_accredited': True,
            'established_year': 2000,
            'description': 'The ECE department offers comprehensive education in electronics, VLSI design, embedded systems, and wireless communication.'
        },
        {
            'name': 'Electrical & Electronics Engineering',
            'short_name': 'EEE',
            'hod_name': 'Dr. P. Suresh',
            'vision': 'To excel in electrical and electronics engineering education and research.',
            'mission_1': 'To provide quality education in power systems and electronics.',
            'mission_2': 'To promote sustainable and renewable energy solutions.',
            'mission_3': 'To develop skilled professionals for the power and electronics industry.',
            'program_name': 'B.E. Electrical & Electronics Engineering',
            'intake': 60,
            'established_year': 2002,
            'description': 'The EEE department focuses on power systems, renewable energy, control systems, and power electronics.'
        },
        {
            'name': 'Mechanical Engineering',
            'short_name': 'MECH',
            'hod_name': 'Dr. V. Sivakumar',
            'vision': 'To be a leading department in mechanical engineering education and innovation.',
            'mission_1': 'To provide comprehensive education in mechanical engineering principles.',
            'mission_2': 'To promote research in advanced manufacturing and thermal engineering.',
            'mission_3': 'To develop engineers capable of designing innovative mechanical systems.',
            'program_name': 'B.E. Mechanical Engineering',
            'intake': 120,
            'is_nba_accredited': True,
            'established_year': 2000,
            'description': 'The Mechanical Engineering department offers education in design, manufacturing, thermal engineering, and automotive technology.'
        },
        {
            'name': 'Civil Engineering',
            'short_name': 'CIVIL',
            'hod_name': 'Dr. R. Murugesan',
            'vision': 'To be recognized for excellence in civil engineering education and infrastructure development.',
            'mission_1': 'To provide quality education in civil engineering and construction technology.',
            'mission_2': 'To promote sustainable construction practices.',
            'mission_3': 'To develop professionals for the infrastructure sector.',
            'program_name': 'B.E. Civil Engineering',
            'intake': 60,
            'established_year': 2003,
            'description': 'The Civil Engineering department focuses on structural engineering, environmental engineering, and construction management.'
        },
    ]
    
    for dept_data in departments_data:
        dept, created = Department.objects.get_or_create(
            short_name=dept_data['short_name'],
            defaults=dept_data
        )
        if created:
            print(f"✓ Created department: {dept.name}")

def create_contact_info():
    """Create contact information"""
    contact, created = ContactInfo.objects.get_or_create(
        id=1,
        defaults={
            'address': 'North Venganallur, Rajapalayam - 626117, Tamil Nadu, India',
            'phone': '9443989323',
            'email': 'rit@ritrjpm.ac.in',
        }
    )
    if created:
        print("✓ Contact information created")
    else:
        print("✓ Contact information already exists")

def main():
    print("\n" + "="*50)
    print("RIT Website Setup - Initializing Database")
    print("="*50 + "\n")
    
    create_homepage()
    create_home_cards()
    create_departments()
    create_contact_info()
    
    print("\n" + "="*50)
    print("Setup completed successfully!")
    print("="*50)
    print("\nNext steps:")
    print("1. Create a superuser: python manage.py createsuperuser")
    print("2. Run the server: python manage.py runserver")
    print("3. Access admin panel: http://localhost:8000/admin")
    print("4. Add more content through the admin panel")
    print("\n")

if __name__ == '__main__':
    main()
