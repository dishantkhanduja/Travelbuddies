from django.contrib import admin
from .models import Contact, Tour, WorkWithUs

@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("title",)}
    list_display = ("title", "tour_type", "slug", "created_at")
    search_fields = ("title", "description", "tour_type")
    list_filter = ("tour_type",)  # Add filter for tour type
    fields = (
        "title",
        "slug",
        "image",
        "tour_type",
        "short_description",
        "description",
        "itinerary_pdf",
        "inclusions",
        "exclusions",
        "other_details",
        "group_expectations",
        "how_to_book",
        "duration",
        "location",
        "created_at",
    )
    readonly_fields = ("created_at",)

@admin.register(WorkWithUs)
class WorkWithUsAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("title",)}
    list_display = ("title", "created_at")
    search_fields = ("title", "short_description", "description")

admin.site.register(Contact)

from django.contrib import admin
from .models import TeamMember

from django.contrib import admin
from .models import TeamMember
from django.utils.html import format_html

@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "email", "preview")

    def preview(self, obj):
        if obj.photo:
            return format_html(
                '<img src="{}" width="50" style="border-radius:5px;" />',
                obj.photo.url
            )
        return "No Image"

from django.contrib import admin
from .models import Feedback

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ("name", "rating", "approved", "created_at")
    list_filter = ("approved", "rating")
    search_fields = ("name", "email", "message")
    list_editable = ("approved",)   # admin can approve directly

