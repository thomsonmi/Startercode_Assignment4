from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem
from drivers.booking_driver import BookingDriver

def test_successful_booking():
    res=BookingSystem().book_ticket(Customer('John',25),Movie('The Batman',20),2)
    assert res['success']

def test_underage_customer():
    res=BookingSystem().book_ticket(Customer('Tim',10),Movie('The Batman',20),1)
    assert not res['success']


def test_acceptance_successful_standard_booking():
    driver = BookingDriver()

    # Given a movie has 20 available seats and a customer is 25 years old
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    # When the customer books 2 tickets
    driver.book_tickets(2)

    # Then the booking is successful and 18 seats remain available
    assert driver.is_booking_successful() is True
    assert driver.get_booked_ticket_count() == 2
    assert driver.get_booking_message() == "Booking successful"
    assert driver.get_remaining_seats() == 18


def test_acceptance_successful_minimum_age_boundary():
    driver = BookingDriver()

    # Given a movie has 5 available seats and a customer is 13 years old
    driver.create_movie("Spider-Man", 5)
    driver.create_customer("Maya", 13)

    # When the customer books 5 tickets
    driver.book_tickets(5)

    # Then the booking is successful and 0 seats remain available
    assert driver.is_booking_successful() is True
    assert driver.get_booked_ticket_count() == 5
    assert driver.get_remaining_seats() == 0


def test_acceptance_underage_customer_fails():
    driver = BookingDriver()

    # Given a movie has 20 available seats and a customer is 12 years old
    driver.create_movie("The Batman", 20)
    driver.create_customer("Tim", 12)

    # When the customer books 1 ticket
    driver.book_tickets(1)

    # Then the booking fails and seat count is unchanged
    assert driver.is_booking_successful() is False
    assert driver.get_booking_message() == "Customer does not meet age requirement"
    assert driver.get_remaining_seats() == 20


def test_acceptance_invalid_ticket_quantity_fails():
    driver = BookingDriver()

    # Given a movie has 20 available seats and a customer is 25 years old
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    # When the customer books 0 tickets
    driver.book_tickets(0)

    # Then the booking fails and seat count is unchanged
    assert driver.is_booking_successful() is False
    assert driver.get_booking_message() == "Invalid ticket quantity"
    assert driver.get_remaining_seats() == 20


def test_acceptance_insufficient_seats_fails():
    driver = BookingDriver()

    # Given a movie has 3 available seats and a customer is 25 years old
    driver.create_movie("Dune", 3)
    driver.create_customer("Sarah", 25)

    # When the customer books 4 tickets
    driver.book_tickets(4)

    # Then the booking fails and seat count is unchanged
    assert driver.is_booking_successful() is False
    assert driver.get_booking_message() == "Not enough seats available"
    assert driver.get_remaining_seats() == 3


def test_acceptance_sold_out_movie_fails():
    driver = BookingDriver()

    # Given a movie has 0 available seats and a customer is 25 years old
    driver.create_movie("Inception", 0)
    driver.create_customer("Alex", 25)

    # When the customer books 1 ticket
    driver.book_tickets(1)

    # Then the booking fails and 0 seats remain
    assert driver.is_booking_successful() is False
    assert driver.get_booking_message() == "Movie sold out"
    assert driver.get_remaining_seats() == 0
    