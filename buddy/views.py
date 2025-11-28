from django.shortcuts import render
from django.http import JsonResponse
from django.core.mail import send_mail
import json
from .models import Contact, Tour, WorkWithUs, TeamMember, Feedback
from django.conf import settings
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

def index(request):
    tours = Tour.objects.order_by('-created_at')[:12]
    works = WorkWithUs.objects.order_by('-created_at')[:12]
    members = TeamMember.objects.all()
    feedbacks = Feedback.objects.filter(approved=True).order_by("-created_at")
    return render(request, 'index.html', {'tours': tours, 'works': works, "members": members, "feedbacks": feedbacks})


from django.shortcuts import render

def about(request):
    return render(request, 'about.html')


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        phone = request.POST.get('phone', '').strip()
        email = request.POST.get('email', '').strip()
        message = request.POST.get('message', '').strip()
        number_of_travelers = request.POST.get('number_of_travelers', '').strip()
        preferred_destination = request.POST.get('preferred_destination', '').strip()
        travel_dates = request.POST.get('travel_dates', '').strip()
        # Only required fields
        if name and phone and email and message:
            contact = Contact.objects.create(
                name=name,
                phone=phone,
                email=email,
                message=message,
                number_of_travelers=number_of_travelers or None,
                preferred_destination=preferred_destination or None,
                travel_dates=travel_dates or None,
            )
            # Send notification email
            subject = f'New Contact Inquiry from {name}'
            body = f"""
Name: {name}
Phone: {phone}
Email: {email}
Message: {message}
Number of Travelers: {number_of_travelers}
Preferred Destination: {preferred_destination}
Travel Dates: {travel_dates}
            """
            send_mail(
                subject,
                body,
                settings.EMAIL_HOST_USER,
                ['parthkh02@gmail.com'],
                fail_silently=True,
            )
            return render(request, 'contact.html', {'success': True})
        else:
            return render(request, 'contact.html', {'error': 'Please fill all required fields.'})
    return render(request, 'contact.html')


def tours(request):
    all_tours = Tour.objects.order_by('-created_at')
    return render(request, 'tour.html', {'tours': all_tours})


def tour_detail(request, slug):
    tour = get_object_or_404(Tour, slug=slug)
    similar_tours = Tour.objects.exclude(id=tour.id)[:4]
    return render(request, 'tour_detail.html', {'tour': tour, 'similar_tours': similar_tours})


def work_detail(request, slug):
    work = get_object_or_404(WorkWithUs, slug=slug)
    latest_works = WorkWithUs.objects.exclude(id=work.id).order_by('-created_at')[:4]
    return render(request, 'work_detail.html', {'work': work, 'latest_works': latest_works})

from django.shortcuts import render
from .models import TeamMember

def team_page(request):
    members = TeamMember.objects.all()
    return render(request, "team.html", {"members": members})

# API Views for Cloudinary integration
@api_view(['GET'])
def api_tours(request):
    tours = Tour.objects.all().order_by('-created_at')
    data = []
    for tour in tours:
        data.append({
            'id': tour.id,
            'title': tour.title,
            'slug': tour.slug,
            'image_url': tour.image.url if tour.image else None,
            'tour_type': tour.tour_type,
            'short_description': tour.short_description,
            'description': tour.description,
            'inclusions': tour.inclusions,
            'exclusions': tour.exclusions,
            'other_details': tour.other_details,
            'group_expectations': tour.group_expectations,
            'how_to_book': tour.how_to_book,
            'duration': tour.duration,
            'location': tour.location,
            'created_at': tour.created_at,
        })
    return Response(data)

@api_view(['GET'])
def api_tour_detail(request, slug):
    tour = get_object_or_404(Tour, slug=slug)
    data = {
        'id': tour.id,
        'title': tour.title,
        'slug': tour.slug,
        'image_url': tour.image.url if tour.image else None,
        'tour_type': tour.tour_type,
        'short_description': tour.short_description,
        'description': tour.description,
        'itinerary_pdf': tour.itinerary_pdf.url if tour.itinerary_pdf else None,
        'inclusions': tour.inclusions,
        'exclusions': tour.exclusions,
        'other_details': tour.other_details,
        'group_expectations': tour.group_expectations,
        'how_to_book': tour.how_to_book,
        'duration': tour.duration,
        'location': tour.location,
        'created_at': tour.created_at,
    }
    return Response(data)

@api_view(['GET'])
def api_works(request):
    works = WorkWithUs.objects.all().order_by('-created_at')
    data = []
    for work in works:
        data.append({
            'id': work.id,
            'title': work.title,
            'slug': work.slug,
            'image_url': work.image.url if work.image else None,
            'short_description': work.short_description,
            'description': work.description,
            'created_at': work.created_at,
        })
    return Response(data)

@api_view(['GET'])
def api_team_members(request):
    members = TeamMember.objects.all()
    data = []
    for member in members:
        data.append({
            'id': member.id,
            'name': member.name,
            'role': member.role,
            'phone': member.phone,
            'email': member.email,
            'photo_url': member.photo.url if member.photo else None,
            'description': member.description,
            'skill1': member.skill1,
            'skill2': member.skill2,
            'instagram': member.instagram,
        })
    return Response(data)


from django.shortcuts import redirect, render
from django.contrib import messages

def feedback(request):
    feedbacks = Feedback.objects.filter(approved=True).order_by('-created_at')
    return render(request, 'feedback.html', {"feedbacks": feedbacks})


def submit_feedback(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")
        rating = int(request.POST.get("rating"))  # FIX

        Feedback.objects.create(
            name=name,
            email=email,
            message=message,
            rating=rating,
            approved=False,
        )

        feedbacks = Feedback.objects.filter(approved=True).order_by('-created_at')
        return render(request, 'feedback.html', {'success': True, 'feedbacks': feedbacks})

    return redirect("/")

