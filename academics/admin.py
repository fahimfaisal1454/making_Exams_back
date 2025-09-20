from django.contrib import admin
from .models import Period, Classroom, TimetableEntry, ExamRoutine, Syllabus, Result, Routine, GalleryItem, GradeScale, GradeBand, ExamScheme, Exam, MarkEntry


@admin.register(Period)
class PeriodAdmin(admin.ModelAdmin):
    list_display = ("order", "name", "start_time", "end_time")
    ordering = ("order",)


@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display = ("name", "capacity")
    search_fields = ("name",)


@admin.register(TimetableEntry)
class TimetableEntryAdmin(admin.ModelAdmin):
    list_display = ("day_of_week", "period", "class_name", "section", "subject", "start_time", "end_time", "created_at")
    list_filter = ("day_of_week", "class_name", "section", "subject")
    search_fields = ("class_name__name", "section__name", "subject__name")




class GradeBandInline(admin.TabularInline):
    model = GradeBand
    extra = 0

@admin.register(GradeScale)
class GradeScaleAdmin(admin.ModelAdmin):
    list_display = ("name","is_active")
    inlines = [GradeBandInline]

@admin.register(ExamScheme)
class ExamSchemeAdmin(admin.ModelAdmin):
    list_display = ("class_name","name","order","is_active")
    list_filter = ("class_name__year","class_name__name","is_active")

@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ("label","class_name","scheme","is_published","created_at")
    list_filter = ("class_name__year","class_name__name","is_published")

@admin.register(MarkEntry)
class MarkEntryAdmin(admin.ModelAdmin):
    list_display = ("exam","class_name","section","subject","student","score","letter","gp","teacher")
    list_filter = ("exam","class_name__name","section__name","subject__name","letter")

admin.site.register(ExamRoutine)
admin.site.register(Syllabus)
admin.site.register(Result)
admin.site.register(Routine)
admin.site.register(GalleryItem)
