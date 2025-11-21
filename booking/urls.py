from django.urls import path
from .views import (
    signup,
    login,
    list_movies,
    movie_shows,
    book_seat,
    cancel_booking,
    my_bookings,
)

urlpatterns = [
    path('signup/', signup, name='signup'),
    path('login/', login, name='login'),
    path('movies/', list_movies, name='list_movies'),
    path('movies/<int:id>/shows/', movie_shows, name='movie_shows'),
    path('shows/<int:id>/book/', book_seat, name='book_seat'),
    path('bookings/<int:id>/cancel/', cancel_booking, name='cancel_booking'),
    path('my-bookings/', my_bookings, name='my_bookings'),
]
