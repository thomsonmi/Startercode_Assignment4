from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie

class BookingDriver:
    """Application Driver separating business intent from system internals."""
    def __init__(self):
        self.system = BookingSystem()
        self.movie = None
        self.customer = None
        self.result = None

    def create_movie(self, title: str, seats: int) -> None:
        self.movie = Movie(title, seats)

    def create_customer(self, name: str, age: int) -> None:
        self.customer = Customer(name, age)

    def book_tickets(self, count: int) -> None:
        self.result = self.system.book_ticket(self.customer, self.movie, count)

    def is_booking_successful(self) -> bool:
        return bool(self.result and self.result.get("success", False))

    def get_booking_message(self) -> str:
        return self.result.get("message", "") if self.result else ""

    def get_booked_ticket_count(self) -> int:
        return self.result.get("tickets", 0) if self.result else 0

    def get_remaining_seats(self) -> int:
        return self.movie.available_seats if self.movie else 0