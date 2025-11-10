from django.db import models
from django.utils.text import slugify


class Homepage(models.Model):
    """Homepage content and cards"""
    institute_name = models.CharField(max_length=200, default="Ramco Institute of Technology")
    vision_heading = models.CharField(max_length=100, default="Vision")
    vision_text = models.TextField()
    mission_heading = models.CharField(max_length=100, default="Mission")
    mission_intro = models.TextField()
    mission_point_1 = models.TextField()
    mission_point_2 = models.TextField()
    mission_point_3 = models.TextField()
    about_heading = models.CharField(max_length=200, default="About Ramco Institute of Technology")
    about_paragraph_1 = models.TextField()
    about_paragraph_2 = models.TextField()
    
    # Hero section
    hero_title = models.CharField(max_length=200, default="Welcome to RIT")
    hero_subtitle = models.CharField(max_length=300, blank=True)
    hero_image = models.ImageField(upload_to='hero/', blank=True, null=True)
    
    class Meta:
        verbose_name_plural = "Homepage Content"
    
    def __str__(self):
        return self.institute_name


class HomeCard(models.Model):
    """Cards displayed on homepage"""
    title = models.CharField(max_length=100)
    subtitle = models.CharField(max_length=200, blank=True)
    link_text = models.CharField(max_length=50, default="Click Here")
    link_url = models.CharField(max_length=200)
    icon = models.CharField(max_length=50, blank=True, help_text="Font Awesome icon class")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.title


class Announcement(models.Model):
    """Announcements and Important Notices"""
    title = models.CharField(max_length=200)
    content = models.TextField()
    date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    is_important = models.BooleanField(default=False, help_text="Show with special highlight")
    link = models.URLField(blank=True, help_text="Optional link for more details")
    attachment = models.FileField(upload_to='announcements/', blank=True, null=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-is_important', '-date', 'order']
    
    def __str__(self):
        return self.title


class Department(models.Model):
    """Academic Departments"""
    name = models.CharField(max_length=200)
    short_name = models.CharField(max_length=20)
    slug = models.SlugField(unique=True, blank=True)
    hod_name = models.CharField(max_length=100)
    hod_photo = models.ImageField(upload_to='hod/', blank=True, null=True)
    vision = models.TextField()
    mission_1 = models.TextField()
    mission_2 = models.TextField(blank=True)
    mission_3 = models.TextField(blank=True)
    
    # Programs
    program_name = models.CharField(max_length=200)
    intake = models.IntegerField()
    
    # Additional info
    is_nba_accredited = models.BooleanField(default=False)
    established_year = models.IntegerField(blank=True, null=True)
    description = models.TextField(blank=True)
    
    # Images
    banner_image = models.ImageField(upload_to='departments/', blank=True, null=True)
    
    class Meta:
        ordering = ['name']
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.short_name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name


class Lab(models.Model):
    """Department Labs"""
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='labs')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='labs/', blank=True, null=True)
    
    def __str__(self):
        return f"{self.name} - {self.department.short_name}"


class ValueAddedCourse(models.Model):
    """Value Added Courses"""
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='courses')
    name = models.CharField(max_length=200)
    partner = models.CharField(max_length=200)
    year = models.CharField(max_length=20)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name


class Faculty(models.Model):
    """Faculty Members"""
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='faculty')
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    qualification = models.CharField(max_length=200)
    experience_years = models.IntegerField()
    area_of_interest = models.TextField()
    nptel_certified = models.BooleanField(default=False)
    publication_count = models.IntegerField(default=0)
    photo = models.ImageField(upload_to='faculty/', blank=True, null=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = "Faculty"
    
    def __str__(self):
        return f"{self.name} - {self.department.short_name}"


class Achievement(models.Model):
    """Student/Faculty Achievements"""
    CATEGORY_CHOICES = [
        ('Institute', 'Institute'),
        ('Faculty', 'Faculty'),
        ('Student', 'Student'),
        ('Team', 'Team'),
    ]
    
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='achievements', blank=True, null=True)
    year = models.IntegerField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    award_name = models.CharField(max_length=300)
    recipient = models.CharField(max_length=200)
    details = models.TextField()
    rank = models.IntegerField(blank=True, null=True)
    image = models.ImageField(upload_to='achievements/', blank=True, null=True)
    date = models.DateField(blank=True, null=True)
    
    class Meta:
        ordering = ['-year', '-date']
    
    def __str__(self):
        return f"{self.award_name} - {self.recipient}"


class ProfessionalSociety(models.Model):
    """Professional Bodies like ISTE"""
    name = models.CharField(max_length=100)
    full_name = models.CharField(max_length=300)
    slug = models.SlugField(unique=True, blank=True)
    membership_since = models.IntegerField()
    faculty_members = models.IntegerField()
    student_members = models.IntegerField()
    description = models.TextField()
    logo = models.ImageField(upload_to='societies/', blank=True, null=True)
    
    class Meta:
        verbose_name_plural = "Professional Societies"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name


class SocietyObjective(models.Model):
    """Objectives of Professional Societies"""
    society = models.ForeignKey(ProfessionalSociety, on_delete=models.CASCADE, related_name='objectives')
    text = models.TextField()
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"{self.society.name} - Objective {self.order}"


class SocietyBenefit(models.Model):
    """Benefits of Professional Societies"""
    society = models.ForeignKey(ProfessionalSociety, on_delete=models.CASCADE, related_name='benefits')
    text = models.TextField()
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"{self.society.name} - Benefit {self.order}"


class SocietyCommitteeMember(models.Model):
    """Committee Members"""
    COMMITTEE_TYPE_CHOICES = [
        ('Faculty', 'Faculty Chapter'),
        ('Student', 'Student Chapter'),
    ]
    
    society = models.ForeignKey(ProfessionalSociety, on_delete=models.CASCADE, related_name='committee_members')
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    committee_type = models.CharField(max_length=20, choices=COMMITTEE_TYPE_CHOICES)
    photo = models.ImageField(upload_to='committee/', blank=True, null=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['committee_type', 'order']
    
    def __str__(self):
        return f"{self.name} - {self.role}"


class SocietyEvent(models.Model):
    """Events conducted by societies"""
    society = models.ForeignKey(ProfessionalSociety, on_delete=models.CASCADE, related_name='events')
    name = models.CharField(max_length=200)
    date = models.DateField()
    participants = models.IntegerField()
    speaker = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='events/', blank=True, null=True)
    
    class Meta:
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.name} - {self.date}"


class PlacementRecord(models.Model):
    """Placement Statistics"""
    academic_year = models.CharField(max_length=20)
    placement_percentage = models.DecimalField(max_digits=5, decimal_places=2)
    total_students = models.IntegerField()
    students_placed = models.IntegerField()
    highest_package = models.DecimalField(max_digits=10, decimal_places=2, help_text="In LPA")
    average_package = models.DecimalField(max_digits=10, decimal_places=2, help_text="In LPA")
    companies_visited = models.IntegerField()
    description = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-academic_year']
    
    def __str__(self):
        return f"Placements {self.academic_year}"


class Recruiter(models.Model):
    """Recruiting Companies"""
    name = models.CharField(max_length=200)
    logo = models.ImageField(upload_to='recruiters/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order', 'name']
    
    def __str__(self):
        return self.name


class Infrastructure(models.Model):
    """Campus Facilities"""
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    capacity = models.IntegerField(blank=True, null=True)
    features = models.TextField()
    usage = models.TextField()
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='infrastructure/', blank=True, null=True)
    
    class Meta:
        verbose_name_plural = "Infrastructure"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name


class AlumniStory(models.Model):
    """Alumni Testimonials"""
    name = models.CharField(max_length=100)
    batch_year = models.IntegerField()
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    current_company = models.CharField(max_length=200)
    designation = models.CharField(max_length=100, blank=True)
    testimonial = models.TextField()
    photo = models.ImageField(upload_to='alumni/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-batch_year']
        verbose_name_plural = "Alumni Stories"
    
    def __str__(self):
        return f"{self.name} - {self.batch_year}"


class NewsEvent(models.Model):
    """News and Events"""
    EVENT_TYPE_CHOICES = [
        ('News', 'News'),
        ('Event', 'Event'),
        ('Workshop', 'Workshop'),
        ('Seminar', 'Seminar'),
        ('Achievement', 'Achievement'),
    ]
    
    title = models.CharField(max_length=300)
    slug = models.SlugField(unique=True, blank=True)
    event_type = models.CharField(max_length=20, choices=EVENT_TYPE_CHOICES)
    date = models.DateField()
    description = models.TextField()
    image = models.ImageField(upload_to='news/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    
    class Meta:
        ordering = ['-date']
        verbose_name_plural = "News & Events"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.title


class ContactInfo(models.Model):
    """Contact Information"""
    address = models.TextField()
    phone = models.CharField(max_length=50)
    email = models.EmailField()
    map_embed = models.TextField(blank=True, help_text="Google Maps embed code")
    
    class Meta:
        verbose_name_plural = "Contact Information"
    
    def __str__(self):
        return "Contact Information"


class DepartmentClub(models.Model):
    """Department Associations/Clubs"""
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='clubs')
    name = models.CharField(max_length=100)
    description = models.TextField()
    logo = models.ImageField(upload_to='clubs/', blank=True, null=True)
    
    def __str__(self):
        return f"{self.name} - {self.department.short_name}"


class ClubEvent(models.Model):
    """Club Events"""
    club = models.ForeignKey(DepartmentClub, on_delete=models.CASCADE, related_name='events')
    name = models.CharField(max_length=200)
    date = models.DateField()
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='club_events/', blank=True, null=True)
    
    class Meta:
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.name} - {self.club.name}"


class AboutPage(models.Model):
    """About Section Pages"""
    PAGE_CHOICES = [
        ('ramco_group', 'Ramco Group'),
        ('trusts', 'Trusts'),
        ('governing_council', 'Governing Council'),
        ('founder_message', 'Founder Chairman Message'),
        ('principal_message', 'Principal Message'),
        ('mandatory_disclosure', 'Mandatory Disclosure'),
        ('information_brochure', 'Information Brochure'),
        ('quality_policy', 'Quality Policy'),
        ('e_governance', 'E-Governance'),
    ]
    
    page_type = models.CharField(max_length=50, choices=PAGE_CHOICES, unique=True)
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='about/', blank=True, null=True)
    pdf_file = models.FileField(upload_to='documents/', blank=True, null=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
        verbose_name = "About Page"
        verbose_name_plural = "About Pages"
    
    def __str__(self):
        return self.title


class GoverningCouncilMember(models.Model):
    """Governing Council Members"""
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=200)
    photo = models.ImageField(upload_to='council/', blank=True, null=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"{self.name} - {self.designation}"


class Admission(models.Model):
    """Admission Information"""
    title = models.CharField(max_length=200, default="Admissions")
    policy_content = models.TextField(help_text="Admission Policy/Eligibility")
    scholarship_content = models.TextField(help_text="Scholarships/Incentives")
    central_govt_scholarships = models.TextField(blank=True)
    state_govt_scholarships = models.TextField(blank=True)
    online_enquiry_email = models.EmailField(default="admissions@ritrjpm.ac.in")
    online_enquiry_phone = models.CharField(max_length=50)
    
    class Meta:
        verbose_name_plural = "Admission Information"
    
    def __str__(self):
        return self.title


class AcademicResource(models.Model):
    """Academic Resources"""
    RESOURCE_TYPE_CHOICES = [
        ('schedule', 'Academic Schedule'),
        ('curriculum', 'Academic Curriculum'),
        ('syllabus', 'Syllabus'),
        ('regulation', 'AU Regulation'),
    ]
    
    resource_type = models.CharField(max_length=50, choices=RESOURCE_TYPE_CHOICES)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    file = models.FileField(upload_to='academics/')
    academic_year = models.CharField(max_length=20, blank=True)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    uploaded_date = models.DateField(auto_now_add=True)
    
    class Meta:
        ordering = ['-uploaded_date']
        verbose_name = "Academic Resource"
    
    def __str__(self):
        return self.title


class PlacementTraining(models.Model):
    """Placement Training Programs"""
    title = models.CharField(max_length=200)
    description = models.TextField()
    duration = models.CharField(max_length=100, blank=True)
    trainer = models.CharField(max_length=200, blank=True)
    academic_year = models.CharField(max_length=20)
    
    def __str__(self):
        return self.title


class PlacementMOU(models.Model):
    """Placement MOUs"""
    company_name = models.CharField(max_length=200)
    mou_date = models.DateField()
    validity_period = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    document = models.FileField(upload_to='placement_mou/', blank=True, null=True)
    
    class Meta:
        verbose_name = "Placement MoU"
        verbose_name_plural = "Placement MoUs"
        ordering = ['-mou_date']
    
    def __str__(self):
        return f"{self.company_name} - {self.mou_date.year}"


class Ideathon(models.Model):
    """Ideathon Events"""
    title = models.CharField(max_length=200)
    date = models.DateField()
    description = models.TextField()
    participants = models.IntegerField(blank=True, null=True)
    winners = models.TextField(blank=True)
    image = models.ImageField(upload_to='ideathon/', blank=True, null=True)
    
    class Meta:
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.title} - {self.date.year}"


class InfrastructureDetail(models.Model):
    """Detailed Infrastructure Information"""
    FACILITY_TYPE_CHOICES = [
        ('library', 'Library'),
        ('hostel', 'Hostel'),
        ('transport', 'Transport'),
        ('seminar_hall', 'Seminar Hall/Video Conference'),
        ('cafeteria', 'Cafeteria'),
        ('sports', 'Sports'),
        ('gym', 'Gym'),
        ('health_centre', 'Health Centre/Counselling'),
        ('stationery', 'Stationery Store'),
        ('auditorium', 'Auditorium'),
        ('atm', 'ATM Facility'),
    ]
    
    facility_type = models.CharField(max_length=50, choices=FACILITY_TYPE_CHOICES)
    title = models.CharField(max_length=200)
    description = models.TextField()
    features = models.TextField(blank=True)
    capacity = models.CharField(max_length=100, blank=True)
    timings = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='infrastructure/', blank=True, null=True)
    
    class Meta:
        verbose_name = "Infrastructure Detail"
        ordering = ['facility_type']
    
    def __str__(self):
        return self.title


class Gallery(models.Model):
    """Event and Campus Gallery"""
    GALLERY_TYPE_CHOICES = [
        ('event', 'Event Gallery'),
        ('campus', 'Campus Gallery'),
    ]
    
    gallery_type = models.CharField(max_length=20, choices=GALLERY_TYPE_CHOICES)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    date = models.DateField(blank=True, null=True)
    
    class Meta:
        verbose_name_plural = "Galleries"
        ordering = ['-date']
    
    def __str__(self):
        return self.title


class GalleryImage(models.Model):
    """Gallery Images"""
    gallery = models.ForeignKey(Gallery, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='gallery/')
    caption = models.CharField(max_length=200, blank=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"{self.gallery.title} - Image {self.order}"


class StudentClub(models.Model):
    """Student Clubs & Societies"""
    CLUB_TYPE_CHOICES = [
        ('technical', 'Technical Club'),
        ('cultural', 'Cultural Club'),
        ('sports', 'Sports Club'),
        ('nss', 'NSS'),
        ('ncc', 'NCC'),
        ('edc', 'EDC/NISP'),
        ('other', 'Other'),
    ]
    
    name = models.CharField(max_length=200)
    club_type = models.CharField(max_length=50, choices=CLUB_TYPE_CHOICES)
    description = models.TextField()
    coordinator = models.CharField(max_length=100, blank=True)
    logo = models.ImageField(upload_to='clubs/', blank=True, null=True)
    
    def __str__(self):
        return self.name


class CollegeMagazine(models.Model):
    """College Magazine/Newsletter"""
    PUBLICATION_TYPE_CHOICES = [
        ('magazine', 'College Magazine'),
        ('newsletter', 'Weekly Newsletter'),
    ]
    
    publication_type = models.CharField(max_length=20, choices=PUBLICATION_TYPE_CHOICES)
    title = models.CharField(max_length=200)
    issue_number = models.CharField(max_length=50, blank=True)
    publish_date = models.DateField()
    description = models.TextField(blank=True)
    cover_image = models.ImageField(upload_to='publications/', blank=True, null=True)
    pdf_file = models.FileField(upload_to='publications/')
    
    class Meta:
        ordering = ['-publish_date']
    
    def __str__(self):
        return f"{self.title} - {self.publish_date}"


class Research(models.Model):
    """Research Overview"""
    overview_content = models.TextField()
    rc_policy = models.TextField(help_text="Research Centre Policy")
    research_incentives = models.TextField(blank=True)
    
    class Meta:
        verbose_name_plural = "Research Information"
    
    def __str__(self):
        return "Research Information"


class PhDAwarded(models.Model):
    """PhD Awarded"""
    scholar_name = models.CharField(max_length=100)
    thesis_title = models.CharField(max_length=300)
    supervisor = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True)
    year_awarded = models.IntegerField()
    
    class Meta:
        ordering = ['-year_awarded']
        verbose_name = "PhD Awarded"
        verbose_name_plural = "PhDs Awarded"
    
    def __str__(self):
        return f"{self.scholar_name} - {self.year_awarded}"


class Publication(models.Model):
    """Research Publications"""
    PUBLICATION_TYPE_CHOICES = [
        ('journal', 'Journal'),
        ('conference', 'Conference'),
        ('book', 'Book Chapter'),
        ('patent', 'Patent'),
    ]
    
    publication_type = models.CharField(max_length=20, choices=PUBLICATION_TYPE_CHOICES)
    title = models.CharField(max_length=300)
    authors = models.CharField(max_length=500)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    journal_name = models.CharField(max_length=200, blank=True)
    year = models.IntegerField()
    doi = models.CharField(max_length=200, blank=True)
    
    class Meta:
        ordering = ['-year']
    
    def __str__(self):
        return self.title


class SponsoredProject(models.Model):
    """Sponsored Research Projects"""
    title = models.CharField(max_length=300)
    principal_investigator = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True)
    funding_agency = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    duration = models.CharField(max_length=100)
    start_date = models.DateField()
    status = models.CharField(max_length=50, choices=[('ongoing', 'Ongoing'), ('completed', 'Completed')])
    
    class Meta:
        ordering = ['-start_date']
    
    def __str__(self):
        return self.title


class IPR(models.Model):
    """Intellectual Property Rights"""
    IPR_TYPE_CHOICES = [
        ('patent', 'Patent'),
        ('copyright', 'Copyright'),
        ('trademark', 'Trademark'),
    ]
    
    ipr_type = models.CharField(max_length=20, choices=IPR_TYPE_CHOICES)
    title = models.CharField(max_length=300)
    inventors = models.CharField(max_length=500)
    application_number = models.CharField(max_length=100)
    filing_date = models.DateField()
    status = models.CharField(max_length=100)
    
    class Meta:
        verbose_name = "IPR"
        verbose_name_plural = "IPRs"
        ordering = ['-filing_date']
    
    def __str__(self):
        return self.title


class ResearchCentre(models.Model):
    """AU Recognized Research Centres"""
    name = models.CharField(max_length=200)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True)
    recognition_date = models.DateField()
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name


class ResearchSupervisor(models.Model):
    """AU Recognized Supervisors"""
    name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True)
    specialization = models.CharField(max_length=200)
    recognition_date = models.DateField()
    
    def __str__(self):
        return self.name


class Consultancy(models.Model):
    """Consultancy Projects"""
    title = models.CharField(max_length=300)
    consultant = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True)
    client = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    year = models.IntegerField()
    
    class Meta:
        verbose_name_plural = "Consultancy Projects"
        ordering = ['-year']
    
    def __str__(self):
        return self.title


class IIIC(models.Model):
    """Institution's Innovation Council"""
    vision = models.TextField()
    mission = models.TextField()
    quality_objectives = models.TextField()
    
    class Meta:
        verbose_name = "IIIC Information"
        verbose_name_plural = "IIIC Information"
    
    def __str__(self):
        return "IIIC Information"


class IIICCoordinator(models.Model):
    """IIIC Department Coordinators"""
    name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True)
    designation = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='iiic/', blank=True, null=True)
    
    def __str__(self):
        return f"{self.name} - {self.department}"


class InstituteMOU(models.Model):
    """Institute MOUs (Industry & Institute)"""
    MOU_TYPE_CHOICES = [
        ('industry', 'Institute-Industry MoU'),
        ('institute', 'Institute-Institute MoU'),
    ]
    
    mou_type = models.CharField(max_length=20, choices=MOU_TYPE_CHOICES)
    partner_name = models.CharField(max_length=200)
    mou_date = models.DateField()
    validity = models.CharField(max_length=100, blank=True)
    purpose = models.TextField()
    document = models.FileField(upload_to='mou/', blank=True, null=True)
    
    class Meta:
        verbose_name = "Institute MoU"
        verbose_name_plural = "Institute MoUs"
        ordering = ['-mou_date']
    
    def __str__(self):
        return f"{self.partner_name} - {self.get_mou_type_display()}"


class MOUActivity(models.Model):
    """MoU Activities"""
    mou = models.ForeignKey(InstituteMOU, on_delete=models.CASCADE, related_name='activities')
    title = models.CharField(max_length=200)
    date = models.DateField()
    description = models.TextField()
    participants = models.IntegerField(blank=True, null=True)
    
    class Meta:
        verbose_name_plural = "MoU Activities"
        ordering = ['-date']
    
    def __str__(self):
        return self.title


class IdeaLab(models.Model):
    """AICTE IDEA Lab"""
    vision = models.TextField()
    facilities = models.TextField()
    
    class Meta:
        verbose_name = "IDEA Lab Information"
        verbose_name_plural = "IDEA Lab Information"
    
    def __str__(self):
        return "IDEA Lab"


class IdeaLabMember(models.Model):
    """IDEA Lab Members"""
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='idealab/', blank=True, null=True)
    
    def __str__(self):
        return self.name


class IdeaLabActivity(models.Model):
    """IDEA Lab Activities/Events"""
    title = models.CharField(max_length=200)
    date = models.DateField()
    description = models.TextField()
    image = models.ImageField(upload_to='idealab_events/', blank=True, null=True)
    
    class Meta:
        verbose_name_plural = "IDEA Lab Activities"
        ordering = ['-date']
    
    def __str__(self):
        return self.title
