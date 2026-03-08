from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count, Q
from django.utils import timezone
from datetime import timedelta
from .models import RoomType, Testimonial, Booking, ContactMessage
from .forms import BookingForm, ContactForm, SignUpForm, LoginForm


def home(request):
    featured_rooms = RoomType.objects.filter(is_featured=True)[:3]
    if not featured_rooms.exists():
        featured_rooms = RoomType.objects.all()[:3]
    testimonials = Testimonial.objects.filter(is_featured=True)[:3]

    # Admin dashboard data
    dashboard = None
    if request.user.is_authenticated and request.user.is_staff:
        today = timezone.now().date()
        thirty_days_ago = today - timedelta(days=30)

        total_bookings = Booking.objects.count()
        pending_bookings = Booking.objects.filter(status='pending').count()
        confirmed_bookings = Booking.objects.filter(status='confirmed').count()
        cancelled_bookings = Booking.objects.filter(status='cancelled').count()
        total_revenue = Booking.objects.filter(
            status__in=['pending', 'confirmed']
        ).aggregate(total=Sum('total_price'))['total'] or 0
        recent_bookings = Booking.objects.select_related('room_type').all()[:8]
        unread_messages = ContactMessage.objects.filter(is_read=False).count()
        total_messages = ContactMessage.objects.count()
        recent_messages = ContactMessage.objects.all()[:5]
        total_rooms = RoomType.objects.count()

        # Bookings this month
        monthly_bookings = Booking.objects.filter(
            created_at__date__gte=thirty_days_ago
        ).count()

        # Check-ins today
        checkins_today = Booking.objects.filter(
            check_in=today, status__in=['pending', 'confirmed']
        ).count()

        # Check-outs today
        checkouts_today = Booking.objects.filter(
            check_out=today, status__in=['pending', 'confirmed']
        ).count()

        dashboard = {
            'total_bookings': total_bookings,
            'pending_bookings': pending_bookings,
            'confirmed_bookings': confirmed_bookings,
            'cancelled_bookings': cancelled_bookings,
            'total_revenue': total_revenue,
            'recent_bookings': recent_bookings,
            'unread_messages': unread_messages,
            'total_messages': total_messages,
            'recent_messages': recent_messages,
            'total_rooms': total_rooms,
            'monthly_bookings': monthly_bookings,
            'checkins_today': checkins_today,
            'checkouts_today': checkouts_today,
        }

    context = {
        'featured_rooms': featured_rooms,
        'testimonials': testimonials,
        'dashboard': dashboard,
    }
    return render(request, 'hotel/home.html', context)


def rooms(request):
    all_rooms = RoomType.objects.all()
    context = {'rooms': all_rooms}
    return render(request, 'hotel/rooms.html', context)


def room_detail(request, slug):
    room = get_object_or_404(RoomType, slug=slug)
    context = {'room': room}
    return render(request, 'hotel/room_detail.html', context)


def booking(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking_obj = form.save()
            messages.success(request, f'Your booking has been confirmed! Booking reference: #{booking_obj.id:04d}. We will send a confirmation to {booking_obj.guest_email}.')
            return redirect('hotel:booking_success')
    else:
        room_slug = request.GET.get('room')
        initial = {}
        if room_slug:
            try:
                room = RoomType.objects.get(slug=room_slug)
                initial['room_type'] = room.id
            except RoomType.DoesNotExist:
                pass
        form = BookingForm(initial=initial)
    context = {'form': form}
    return render(request, 'hotel/booking.html', context)


def booking_success(request):
    return render(request, 'hotel/booking_success.html')


def about(request):
    return render(request, 'hotel/about.html')


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you for your message! We will get back to you shortly.')
            return redirect('hotel:contact')
    else:
        form = ContactForm()
    context = {'form': form}
    return render(request, 'hotel/contact.html', context)


def dining(request):
    return render(request, 'hotel/dining.html')


def spa(request):
    return render(request, 'hotel/spa.html')


# ===== AUTHENTICATION VIEWS =====

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('hotel:home')
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome to Grand Azure, {user.first_name}! Your account has been created successfully.')
            return redirect('hotel:home')
    else:
        form = SignUpForm()
    return render(request, 'hotel/signup.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('hotel:home')
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            next_url = request.GET.get('next', 'hotel:home')
            return redirect(next_url)
    else:
        form = LoginForm()
    return render(request, 'hotel/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully. See you next time!')
    return redirect('hotel:home')


# ===== ADMIN DASHBOARD ACTIONS =====

@login_required
def update_booking_status(request, booking_id, status):
    if not request.user.is_staff:
        messages.error(request, 'You do not have permission to perform this action.')
        return redirect('hotel:home')
    booking_obj = get_object_or_404(Booking, id=booking_id)
    if status in ['confirmed', 'cancelled', 'pending']:
        booking_obj.status = status
        booking_obj.save()
        messages.success(request, f'Booking #{booking_obj.id:04d} has been {status}.')
    return redirect('hotel:home')


@login_required
def mark_message_read(request, message_id):
    if not request.user.is_staff:
        messages.error(request, 'You do not have permission to perform this action.')
        return redirect('hotel:home')
    msg = get_object_or_404(ContactMessage, id=message_id)
    msg.is_read = True
    msg.save()
    messages.success(request, f'Message from {msg.name} marked as read.')
    return redirect('hotel:home')


@login_required
def profile_view(request):
    user_bookings = Booking.objects.filter(guest_email=request.user.email).select_related('room_type')
    context = {
        'bookings': user_bookings,
        'user': request.user
    }
    return render(request, 'hotel/profile.html', context)

