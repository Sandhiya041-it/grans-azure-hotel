from django.urls import path
from . import views

app_name = 'hotel'

urlpatterns = [
    path('', views.home, name='home'),
    path('rooms/', views.rooms, name='rooms'),
    path('rooms/<slug:slug>/', views.room_detail, name='room_detail'),
    path('booking/', views.booking, name='booking'),
    path('booking/success/', views.booking_success, name='booking_success'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('dining/', views.dining, name='dining'),
    path('spa/', views.spa, name='spa'),

    # Authentication
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),

    # Admin dashboard actions
    path('dashboard/booking/<int:booking_id>/status/<str:status>/', views.update_booking_status, name='update_booking_status'),
    path('dashboard/message/<int:message_id>/read/', views.mark_message_read, name='mark_message_read'),
]
