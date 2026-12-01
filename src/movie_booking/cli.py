from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


def main():
    system = BookingSystem()
    movie = Movie("Spiderman", 20)
    customer = Customer("Tony", 25)
    result = system.book_ticket(customer, movie, 2)

    print(f"Movie: {movie.title}")
    print(f"Customer: {customer.name} (Age: {customer.age})")
    print(f"Status: {result['message']}")
    print(f"Remaining Seats: {movie.available_seats}")


if __name__ == "__main__":
    main()