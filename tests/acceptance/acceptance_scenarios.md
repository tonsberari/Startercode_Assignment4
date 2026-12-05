Feature: Movie Ticket Booking



Scenario: Successful booking

Given a movie has 20 available seats

And a customer is 25 years old

When the customer books 2 tickets

Then the booking is successful

And 18 seats remain available



Scenario: Customer meets minimum age requirement

Given a movie has 1 available seat

And a customer is 13 years old

When the customer books 1 ticket

Then the booking is successful

And 0 seats remain available



Scenario: Underage customer

Given a movie has 20 available seats

And a customer is 12 years old

When the customer books 1 ticket

Then the booking fails

And the message is Customer does not meet age requirement

And 20 seats remain available



Scenario: Zero ticket quantity

Given a movie has 20 available seats

And a customer is 25 years old

When the customer books 0 tickets

Then the booking fails

And the message is Invalid ticket quantity

And 20 seats remain available



Scenario: Negative ticket quantity

Given a movie has 20 available seats

And a customer is 25 years old

When the customer books -2 tickets

Then the booking fails

And the message is Invalid ticket quantity

And 20 seats remain available



Scenario: Insufficient seats

Given a movie has 3 available seats

And a customer is 25 years old

When the customer books 5 tickets

Then the booking fails

And the message is Not enough seats available

And 3 seats remain available



Scenario: Sold out movie

Given a movie has 0 available seats

And a customer is 25 years old

When the customer books 1 ticket

Then the booking fails

And the message is Movie sold out

And 0 seats remain available

