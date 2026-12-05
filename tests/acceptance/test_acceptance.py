from drivers.booking_driver import BookingDriver


def test_successful_booking():
    # Given
    driver = BookingDriver()
    driver.create_movie("Avatar", 20)
    driver.create_customer("Alex", 25)

    # When
    driver.book_tickets(2)

    # Then
    assert driver.booking_successful()
    assert driver.get_available_seats() == 18


def test_minimum_age_requirement():
    # Given
    driver = BookingDriver()
    driver.create_movie("Avatar", 1)
    driver.create_customer("Sam", 13)

    # When
    driver.book_tickets(1)

    # Then
    assert driver.booking_successful()
    assert driver.get_available_seats() == 0


def test_underage_customer():
    # Given
    driver = BookingDriver()
    driver.create_movie("Avatar", 20)
    driver.create_customer("Tim", 12)

    # When
    driver.book_tickets(1)

    # Then
    assert not driver.booking_successful()
    assert driver.get_booking_message() == "Customer does not meet age requirement"
    assert driver.get_available_seats() == 20


def test_zero_ticket_quantity():
    # Given
    driver = BookingDriver()
    driver.create_movie("Avatar", 20)
    driver.create_customer("Alex", 25)

    # When
    driver.book_tickets(0)

    # Then
    assert not driver.booking_successful()
    assert driver.get_booking_message() == "Invalid ticket quantity"
    assert driver.get_available_seats() == 20


def test_negative_ticket_quantity():
    # Given
    driver = BookingDriver()
    driver.create_movie("Avatar", 20)
    driver.create_customer("Alex", 25)

    # When
    driver.book_tickets(-2)

    # Then
    assert not driver.booking_successful()
    assert driver.get_booking_message() == "Invalid ticket quantity"
    assert driver.get_available_seats() == 20


def test_insufficient_seats():
    # Given
    driver = BookingDriver()
    driver.create_movie("Avatar", 3)
    driver.create_customer("Alex", 25)

    # When
    driver.book_tickets(5)

    # Then
    assert not driver.booking_successful()
    assert driver.get_booking_message() == "Not enough seats available"
    assert driver.get_available_seats() == 3


def test_sold_out_movie():
    # Given
    driver = BookingDriver()
    driver.create_movie("Avatar", 0)
    driver.create_customer("Alex", 25)

    # When
    driver.book_tickets(1)

    # Then
    assert not driver.booking_successful()
    assert driver.get_booking_message() == "Movie sold out"
    assert driver.get_available_seats() == 0