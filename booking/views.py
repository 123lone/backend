from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Movie, Show, Booking
from .serializers import MovieSerializer, ShowSerializer, BookingSerializer


@api_view(['POST'])
def signup(request):
    username = request.data.get('username')
    password = request.data.get('password')

    if User.objects.filter(username=username).exists():
        return Response({'error': 'Username already exists'})

    User.objects.create_user(username=username, password=password)
    return Response({'message': 'User registered successfully'})


@api_view(['POST'])
def login(request):
    user = authenticate(
        username=request.data.get('username'),
        password=request.data.get('password')
    )

    if user:
        refresh = RefreshToken.for_user(user)
        return Response({
            'access': str(refresh.access_token),
            'refresh': str(refresh)
        })

    return Response({'error': 'Invalid Credentials'})


@api_view(['GET'])
def list_movies(request):
    movies = Movie.objects.all()
    return Response(MovieSerializer(movies, many=True).data)


@api_view(['GET'])
def movie_shows(request, id):
    shows = Show.objects.filter(movie_id=id)
    return Response(ShowSerializer(shows, many=True).data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def book_seat(request, id):
    seat = request.data.get('seat_number')
    show = Show.objects.get(id=id)

    if Booking.objects.filter(show=show, seat_number=seat, status='booked').exists():
        return Response({'error': 'Seat already booked'})

    if Booking.objects.filter(show=show, status='booked').count() >= show.total_seats:
        return Response({'error': 'Show full'})

    Booking.objects.create(
        user=request.user,
        show=show,
        seat_number=seat,
        status='booked'
    )

    return Response({'message': 'Seat booked successfully'})


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def cancel_booking(request, id):
    booking = Booking.objects.get(id=id, user=request.user)
    booking.status = 'cancelled'
    booking.save()
    return Response({'message': 'Booking cancelled'})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)
    return Response(BookingSerializer(bookings, many=True).data)
