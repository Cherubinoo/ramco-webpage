from django.contrib import admin
from .models import (
    Homepage, HomeCard, Announcement, Department, Lab, ValueAddedCourse,
    Faculty, Achievement, ProfessionalSociety, SocietyObjective,
    SocietyBenefit, SocietyCommitteeMember, SocietyEvent,
    PlacementRecord, Recruiter, Infrastructure, AlumniStory,
    NewsEvent, ContactInfo, DepartmentClub, ClubEvent,
    AboutPage, GoverningCouncilMember, Admission, AcademicResource,
    PlacementTraining, PlacementMOU, Ideathon, InfrastructureDetail,
    Gallery, GalleryImage, StudentClub, CollegeMagazine,
    Research, PhDAwarded, Publication, SponsoredProject, IPR,
    ResearchCentre, ResearchSupervisor, Consultancy,
    IIIC, IIICCoordinator, InstituteMOU, MOUActivity,
    IdeaLab, IdeaLabMember, IdeaLabActivity
)


@admin.register(Homepage)
class HomepageAdmin(admin.ModelAdmin):
    list_display = ['institute_name']
    fieldsets = (
        ('Hero Section', {
            'fields': ('institute_name', 'hero_title', 'hero_subtitle', 'hero_image')
        }),
        ('Vision', {
            'fields': ('vision_heading', 'vision_text')
        }),
        ('Mission', {
            'fields': ('mission_heading', 'mission_intro', 'mission_point_1', 'mission_point_2', 'mission_point_3')
        }),
        ('About', {
            'fields': ('about_heading', 'about_paragraph_1', 'about_paragraph_2')
        }),
    )


@admin.register(HomeCard)
class HomeCardAdmin(admin.ModelAdmin):
    list_display = ['title', 'subtitle', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['is_active']


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['title', 'date', 'is_important', 'is_active', 'order']
    list_editable = ['is_important', 'is_active', 'order']
    list_filter = ['is_important', 'is_active', 'date']
    search_fields = ['title', 'content']
    date_hierarchy = 'date'


class LabInline(admin.TabularInline):
    model = Lab
    extra = 1


class ValueAddedCourseInline(admin.TabularInline):
    model = ValueAddedCourse
    extra = 1


class DepartmentClubInline(admin.TabularInline):
    model = DepartmentClub
    extra = 1


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'short_name', 'hod_name', 'intake', 'is_nba_accredited']
    list_filter = ['is_nba_accredited']
    search_fields = ['name', 'short_name']
    prepopulated_fields = {'slug': ('short_name',)}
    inlines = [LabInline, ValueAddedCourseInline, DepartmentClubInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'short_name', 'slug', 'description', 'established_year', 'banner_image')
        }),
        ('Head of Department', {
            'fields': ('hod_name', 'hod_photo')
        }),
        ('Vision & Mission', {
            'fields': ('vision', 'mission_1', 'mission_2', 'mission_3')
        }),
        ('Program Details', {
            'fields': ('program_name', 'intake', 'is_nba_accredited')
        }),
    )


@admin.register(Lab)
class LabAdmin(admin.ModelAdmin):
    list_display = ['name', 'department']
    list_filter = ['department']
    search_fields = ['name']


@admin.register(ValueAddedCourse)
class ValueAddedCourseAdmin(admin.ModelAdmin):
    list_display = ['name', 'department', 'partner', 'year']
    list_filter = ['department', 'year']
    search_fields = ['name', 'partner']


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ['name', 'department', 'designation', 'experience_years', 'publication_count', 'order']
    list_filter = ['department', 'designation', 'nptel_certified']
    search_fields = ['name', 'area_of_interest']
    list_editable = ['order']


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ['award_name', 'recipient', 'category', 'year', 'department']
    list_filter = ['category', 'year', 'department']
    search_fields = ['award_name', 'recipient']
    date_hierarchy = 'date'


class SocietyObjectiveInline(admin.TabularInline):
    model = SocietyObjective
    extra = 1


class SocietyBenefitInline(admin.TabularInline):
    model = SocietyBenefit
    extra = 1


class SocietyCommitteeMemberInline(admin.TabularInline):
    model = SocietyCommitteeMember
    extra = 1


@admin.register(ProfessionalSociety)
class ProfessionalSocietyAdmin(admin.ModelAdmin):
    list_display = ['name', 'full_name', 'membership_since', 'faculty_members', 'student_members']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [SocietyObjectiveInline, SocietyBenefitInline, SocietyCommitteeMemberInline]


@admin.register(SocietyEvent)
class SocietyEventAdmin(admin.ModelAdmin):
    list_display = ['name', 'society', 'date', 'participants']
    list_filter = ['society', 'date']
    search_fields = ['name', 'speaker']
    date_hierarchy = 'date'


@admin.register(PlacementRecord)
class PlacementRecordAdmin(admin.ModelAdmin):
    list_display = ['academic_year', 'placement_percentage', 'students_placed', 'highest_package', 'average_package']
    list_filter = ['academic_year']


@admin.register(Recruiter)
class RecruiterAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_featured', 'order']
    list_editable = ['is_featured', 'order']
    list_filter = ['is_featured']


@admin.register(Infrastructure)
class InfrastructureAdmin(admin.ModelAdmin):
    list_display = ['name', 'capacity']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(AlumniStory)
class AlumniStoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'batch_year', 'department', 'current_company', 'is_featured']
    list_filter = ['batch_year', 'department', 'is_featured']
    list_editable = ['is_featured']
    search_fields = ['name', 'current_company']


@admin.register(NewsEvent)
class NewsEventAdmin(admin.ModelAdmin):
    list_display = ['title', 'event_type', 'date', 'is_featured', 'department']
    list_filter = ['event_type', 'is_featured', 'department', 'date']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'date'


@admin.register(ContactInfo)
class ContactInfoAdmin(admin.ModelAdmin):
    list_display = ['phone', 'email']


class ClubEventInline(admin.TabularInline):
    model = ClubEvent
    extra = 1


@admin.register(DepartmentClub)
class DepartmentClubAdmin(admin.ModelAdmin):
    list_display = ['name', 'department']
    list_filter = ['department']
    inlines = [ClubEventInline]


@admin.register(ClubEvent)
class ClubEventAdmin(admin.ModelAdmin):
    list_display = ['name', 'club', 'date']
    list_filter = ['club', 'date']
    date_hierarchy = 'date'


# About Section
@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    list_display = ['title', 'page_type', 'order']
    list_filter = ['page_type']
    list_editable = ['order']


@admin.register(GoverningCouncilMember)
class GoverningCouncilMemberAdmin(admin.ModelAdmin):
    list_display = ['name', 'designation', 'order']
    list_editable = ['order']


# Admissions
@admin.register(Admission)
class AdmissionAdmin(admin.ModelAdmin):
    list_display = ['title', 'online_enquiry_email', 'online_enquiry_phone']


# Academics
@admin.register(AcademicResource)
class AcademicResourceAdmin(admin.ModelAdmin):
    list_display = ['title', 'resource_type', 'academic_year', 'department', 'uploaded_date']
    list_filter = ['resource_type', 'academic_year', 'department']
    search_fields = ['title', 'description']


# Placements - Additional
@admin.register(PlacementTraining)
class PlacementTrainingAdmin(admin.ModelAdmin):
    list_display = ['title', 'academic_year', 'duration']
    list_filter = ['academic_year']


@admin.register(PlacementMOU)
class PlacementMOUAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'mou_date', 'validity_period']
    list_filter = ['mou_date']
    date_hierarchy = 'mou_date'


@admin.register(Ideathon)
class IdeathonAdmin(admin.ModelAdmin):
    list_display = ['title', 'date', 'participants']
    list_filter = ['date']
    date_hierarchy = 'date'


# Infrastructure - Detailed
@admin.register(InfrastructureDetail)
class InfrastructureDetailAdmin(admin.ModelAdmin):
    list_display = ['title', 'facility_type', 'capacity']
    list_filter = ['facility_type']


# Gallery
class GalleryImageInline(admin.TabularInline):
    model = GalleryImage
    extra = 3


@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ['title', 'gallery_type', 'date']
    list_filter = ['gallery_type', 'date']
    inlines = [GalleryImageInline]


# Student Activities
@admin.register(StudentClub)
class StudentClubAdmin(admin.ModelAdmin):
    list_display = ['name', 'club_type', 'coordinator']
    list_filter = ['club_type']


@admin.register(CollegeMagazine)
class CollegeMagazineAdmin(admin.ModelAdmin):
    list_display = ['title', 'publication_type', 'issue_number', 'publish_date']
    list_filter = ['publication_type', 'publish_date']
    date_hierarchy = 'publish_date'


# Research
@admin.register(Research)
class ResearchAdmin(admin.ModelAdmin):
    list_display = ['__str__']


@admin.register(PhDAwarded)
class PhDAwardedAdmin(admin.ModelAdmin):
    list_display = ['scholar_name', 'supervisor', 'department', 'year_awarded']
    list_filter = ['year_awarded', 'department']
    search_fields = ['scholar_name', 'thesis_title']


@admin.register(Publication)
class PublicationAdmin(admin.ModelAdmin):
    list_display = ['title', 'publication_type', 'year', 'department']
    list_filter = ['publication_type', 'year', 'department']
    search_fields = ['title', 'authors']


@admin.register(SponsoredProject)
class SponsoredProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'principal_investigator', 'funding_agency', 'amount', 'status']
    list_filter = ['status', 'department']
    search_fields = ['title', 'principal_investigator']


@admin.register(IPR)
class IPRAdmin(admin.ModelAdmin):
    list_display = ['title', 'ipr_type', 'application_number', 'filing_date', 'status']
    list_filter = ['ipr_type', 'status']
    search_fields = ['title', 'inventors']


@admin.register(ResearchCentre)
class ResearchCentreAdmin(admin.ModelAdmin):
    list_display = ['name', 'department', 'recognition_date']
    list_filter = ['department']


@admin.register(ResearchSupervisor)
class ResearchSupervisorAdmin(admin.ModelAdmin):
    list_display = ['name', 'department', 'specialization']
    list_filter = ['department']


@admin.register(Consultancy)
class ConsultancyAdmin(admin.ModelAdmin):
    list_display = ['title', 'consultant', 'client', 'amount', 'year']
    list_filter = ['year', 'department']


# IIIC
@admin.register(IIIC)
class IIICAdmin(admin.ModelAdmin):
    list_display = ['__str__']


@admin.register(IIICCoordinator)
class IIICCoordinatorAdmin(admin.ModelAdmin):
    list_display = ['name', 'department', 'designation']
    list_filter = ['department']


# MOUs
class MOUActivityInline(admin.TabularInline):
    model = MOUActivity
    extra = 1


@admin.register(InstituteMOU)
class InstituteMOUAdmin(admin.ModelAdmin):
    list_display = ['partner_name', 'mou_type', 'mou_date', 'validity']
    list_filter = ['mou_type', 'mou_date']
    inlines = [MOUActivityInline]


# IDEA Lab
@admin.register(IdeaLab)
class IdeaLabAdmin(admin.ModelAdmin):
    list_display = ['__str__']


@admin.register(IdeaLabMember)
class IdeaLabMemberAdmin(admin.ModelAdmin):
    list_display = ['name', 'designation', 'role']


@admin.register(IdeaLabActivity)
class IdeaLabActivityAdmin(admin.ModelAdmin):
    list_display = ['title', 'date']
    list_filter = ['date']
    date_hierarchy = 'date'


# Customize admin site
admin.site.site_header = "RIT Administration"
admin.site.site_title = "RIT Admin Portal"
admin.site.index_title = "Welcome to RIT Administration"
