Feature: Movie Ticket Booking
Scenario: Successful booking
Given a movie has 20 seats
And a customer is 25 years old
When 2 tickets are booked
Then booking succeeds

Scenario: Underage customer
Given a movie has 13 seats avaiable
a customer is 12 years old
When 2 tickets are booked
the booking is unsuccsseful

Scenario: Invalid ticket quantity
Given a movie has 14 seats available
and a customer is 29 years old
and 0 tickets are booked.
The booking fails and with invalid qt ticket
14 seats reamaining

Scenario: Insufficient seats
Given a movie has 3 seats
and a customer 29 years old 
when 4 tickets are booked,
the booking fails, with not enough seats avail
3 seats remain

Scenario: Sold out moviet
Give a movie has 0 availalb eseat 
and a customer is 40 years old
When 1 ticket is booked,
the booking fails with movie sold out
and 0 seats reamain avail