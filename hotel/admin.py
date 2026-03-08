from django.contrib import admin
from .models import RoomType, Booking, ContactMessage, Testimonial


@admin.register(RoomType)
class RoomTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'price_per_night', 'capacity', 'is_featured']
    list_filter = ['is_featured']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['guest_name', 'room_type', 'check_in', 'check_out', 'status', 'total_price']
    list_filter = ['status', 'check_in']
    search_fields = ['guest_name', 'guest_email']


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'subject', 'created_at', 'is_read']
    list_filter = ['is_read']


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['guest_name', 'rating', 'is_featured']
    list_filter = ['is_featured', 'rating']
