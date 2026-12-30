from database import get_connection


def add_booking():

    db = get_connection()
    cursor = db.cursor()

    booking_id = input("Enter Booking ID: ")

    cursor.execute(
        "SELECT * FROM booking WHERE booking_id = %s",
        (booking_id,)
    )

    if cursor.fetchone():
        print("Booking ID already exists!")
        cursor.close()
        db.close()
        return

    name = input("Enter Customer Name: ")
    movie = input("Enter Movie Name: ")
    show_time = input("Enter Show Time: ")

    try:
        seats = int(input("Enter Number of Seats: "))
        price = float(input("Enter Price per Seat: "))

        if seats <= 0 or price < 0:
            print("Invalid seats or price!")
            cursor.close()
            db.close()
            return

    except ValueError:
        print("Please enter valid numeric values!")
        cursor.close()
        db.close()
        return

    total_amount = seats * price

    query = """
        INSERT INTO booking
        (booking_id, customer_name, movie_name,
         show_time, seats, total_amount)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (
        booking_id, name, movie,
        show_time, seats, total_amount
    )

    cursor.execute(query, values)
    db.commit()

    print("Booking Added Successfully!")

    cursor.close()
    db.close()




def view_bookings():

    db = get_connection()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM booking")

    bookings = cursor.fetchall()

    if not bookings:
        print("No Booking Available!")

    else:
        print("\n========== ALL BOOKINGS ==========")

        for booking in bookings:

            print("--------------------------------")
            print("Booking ID:", booking[0])
            print("Customer Name:", booking[1])
            print("Movie Name:", booking[2])
            print("Show Time:", booking[3])
            print("Seats:", booking[4])
            print("Total Amount:", booking[5])

    cursor.close()
    db.close()




def search_booking():

    db = get_connection()
    cursor = db.cursor()

    booking_id = input("Enter Booking ID to Search: ")

    query = "SELECT * FROM booking WHERE booking_id = %s"

    cursor.execute(query, (booking_id,))

    booking = cursor.fetchone()

    if booking:

        print("\nBooking Found!")
        print("--------------------------------")
        print("Booking ID:", booking[0])
        print("Customer Name:", booking[1])
        print("Movie Name:", booking[2])
        print("Show Time:", booking[3])
        print("Seats:", booking[4])
        print("Total Amount:", booking[5])

    else:
        print("Booking Not Found!")

    cursor.close()
    db.close()



def update_booking():

    db = get_connection()
    cursor = db.cursor()

    booking_id = input("Enter Booking ID to Update: ")

    cursor.execute(
        "SELECT * FROM booking WHERE booking_id = %s",
        (booking_id,)
    )

    booking = cursor.fetchone()

    if not booking:
        print("Booking Not Found!")
        cursor.close()
        db.close()
        return

    print("\n1. Update Customer Name")
    print("2. Update Movie Name")
    print("3. Update Show Time")
    print("4. Update Number of Seats")

    choice = input("Enter Your Choice: ")

    if choice == "1":

        name = input("Enter New Customer Name: ")

        query = """
            UPDATE booking
            SET customer_name = %s
            WHERE booking_id = %s
        """

        cursor.execute(query, (name, booking_id))

    elif choice == "2":

        movie = input("Enter New Movie Name: ")

        query = """
            UPDATE booking
            SET movie_name = %s
            WHERE booking_id = %s
        """

        cursor.execute(query, (movie, booking_id))

    elif choice == "3":

        show_time = input("Enter New Show Time: ")

        query = """
            UPDATE booking
            SET show_time = %s
            WHERE booking_id = %s
        """

        cursor.execute(query, (show_time, booking_id))

    elif choice == "4":

        try:
            seats = int(input("Enter New Number of Seats: "))
            price = float(input("Enter Price per Seat: "))

            if seats <= 0 or price < 0:
                print("Invalid seats or price!")
                cursor.close()
                db.close()
                return

        except ValueError:
            print("Please enter valid numeric values!")
            cursor.close()
            db.close()
            return

        total_amount = seats * price

        query = """
            UPDATE booking
            SET seats = %s, total_amount = %s
            WHERE booking_id = %s
        """

        cursor.execute(query, (seats, total_amount, booking_id))

    else:
        print("Invalid Choice!")
        cursor.close()
        db.close()
        return

    db.commit()

    print("Booking Updated Successfully!")

    cursor.close()
    db.close()




def delete_booking():

    db = get_connection()
    cursor = db.cursor()

    booking_id = input("Enter Booking ID to Delete: ")

    query = "DELETE FROM booking WHERE booking_id = %s"

    cursor.execute(query, (booking_id,))

    db.commit()

    if cursor.rowcount > 0:
        print("Booking Deleted Successfully!")
    else:
        print("Booking Not Found!")

    cursor.close()
    db.close()



def main():

    while True:

        print("\n================================")
        print("       MOVIE BOOKING SYSTEM")
        print("================================")

        print("1. Add Booking")
        print("2. View All Bookings")
        print("3. Search Booking")
        print("4. Update Booking")
        print("5. Delete Booking")
        print("6. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_booking()

        elif choice == "2":
            view_bookings()

        elif choice == "3":
            search_booking()

        elif choice == "4":
            update_booking()

        elif choice == "5":
            delete_booking()

        elif choice == "6":
            print("Thank You for Using Movie Booking System!")
            break

        else:
            print("Invalid Choice! Please Try Again!")




if __name__ == "__main__":
    main()
