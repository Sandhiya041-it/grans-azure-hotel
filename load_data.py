import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hotel_project.settings')
django.setup()

from hotel.models import RoomType, Testimonial

# Create Room Types
rooms_data = [
    {
        'name': 'Deluxe Room',
        'slug': 'deluxe-room',
        'description': 'Step into our elegantly appointed Deluxe Room, where modern sophistication meets timeless comfort. Featuring a plush king-size bed with premium Egyptian cotton linens, a spacious marble bathroom with rainfall shower, and floor-to-ceiling windows offering stunning city views. Each room is equipped with a 55-inch smart TV, Nespresso machine, minibar, in-room safe, and complimentary high-speed WiFi. The perfect retreat after a day of exploration.',
        'short_description': 'Elegantly appointed with modern amenities and stunning city views from floor-to-ceiling windows.',
        'price_per_night': 299,
        'capacity': 2,
        'size_sqft': 450,
        'amenities': 'King-Size Bed, City View, Rainfall Shower, 55" Smart TV, Nespresso Machine, Minibar, In-Room Safe, High-Speed WiFi, Iron & Ironing Board, 24/7 Room Service',
        'is_featured': True,
    },
    {
        'name': 'Executive Suite',
        'slug': 'executive-suite',
        'description': 'Our Executive Suite redefines luxury living with a spacious separate living area, premium furnishings, and breathtaking panoramic ocean views. The master bedroom features a king-size bed with a pillow menu, while the living area offers a comfortable sofa, work desk, and entertainment system. The marble bathroom includes both a deep soaking tub and a walk-in rainfall shower. Enjoy exclusive access to our Executive Lounge with complimentary breakfast, afternoon tea, and evening cocktails.',
        'short_description': 'Spacious suite with separate living area, premium furnishings, and panoramic ocean views.',
        'price_per_night': 549,
        'capacity': 3,
        'size_sqft': 750,
        'amenities': 'King-Size Bed, Ocean View, Separate Living Area, Deep Soaking Tub, Walk-in Shower, 65" Smart TV, Nespresso Machine, Full Minibar, Executive Lounge Access, Pillow Menu, Work Desk, Complimentary Breakfast',
        'is_featured': True,
    },
    {
        'name': 'Presidential Suite',
        'slug': 'presidential-suite',
        'description': 'The Presidential Suite is the pinnacle of luxury at Grand Azure Hotel. Spanning 1,200 square feet, this magnificent suite features a grand living room, private dining area, master bedroom with a custom-designed bed, and two opulent marble bathrooms. A private balcony offers sweeping sunset views over the ocean. Guests enjoy a dedicated butler, private check-in, complimentary airport transfers in our luxury fleet, and access to all exclusive hotel amenities.',
        'short_description': 'The ultimate in luxury with private balcony, marble bathrooms, and dedicated butler service.',
        'price_per_night': 999,
        'capacity': 4,
        'size_sqft': 1200,
        'amenities': 'King-Size Custom Bed, Private Balcony, Ocean & Sunset Views, 2 Marble Bathrooms, Private Dining Area, Grand Living Room, 75" Smart TV, Premium Sound System, Dedicated Butler, Private Check-in, Airport Transfers, Executive Lounge, Pillow Menu, Walk-in Closet, Jacuzzi Tub',
        'is_featured': True,
    },
]

for room_data in rooms_data:
    room, created = RoomType.objects.get_or_create(
        slug=room_data['slug'],
        defaults=room_data
    )
    status = 'Created' if created else 'Already exists'
    print(f'{status}: {room.name}')

# Create Testimonials
testimonials_data = [
    {
        'guest_name': 'Sarah & James Mitchell',
        'location': 'London, United Kingdom',
        'rating': 5,
        'review': 'An absolutely magical experience. The attention to detail, the warmth of the staff, and the stunning views made our anniversary truly unforgettable. The Presidential Suite was beyond our wildest dreams.',
        'is_featured': True,
    },
    {
        'guest_name': 'Rajesh Patel',
        'location': 'Mumbai, India',
        'rating': 5,
        'review': 'The Presidential Suite exceeded all expectations. The private balcony overlooking the ocean, the marble bathroom, the dedicated butler — pure bliss. Grand Azure has set a new standard for luxury.',
        'is_featured': True,
    },
    {
        'guest_name': 'Emma Thompson',
        'location': 'New York, USA',
        'rating': 5,
        'review': 'From the moment we arrived, we felt like royalty. The spa treatments were divine, and the Azura restaurant served the best meal we have ever had. Simply outstanding in every way.',
        'is_featured': True,
    },
]

for test_data in testimonials_data:
    testimonial, created = Testimonial.objects.get_or_create(
        guest_name=test_data['guest_name'],
        defaults=test_data
    )
    status = 'Created' if created else 'Already exists'
    print(f'{status}: {testimonial.guest_name}')

print('\n✅ Sample data loaded successfully!')
