from booking_system import BookingSystem
from customer import Customer
from movie import Movie

def main():
        system = BookingSystem()
        movie = Movie("Your Name",35)
        customer = ("Tony", 12)
        result = system.book_ticket(customer,movie,2)

        print(f"Movie: {movie.title}")
        print(f"Customer: {customer.name} (Age: {customer.age})")
        print(f"Status: {result['message']}")
        print(f"Remaining Seats: {movie.available_seats}")


if __name__ == "__main__":
    main()
        