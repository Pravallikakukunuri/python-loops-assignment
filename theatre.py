total_seats = 350
remaining_seats = total_seats

total_booking = 0
tickets_sold = 0
rejected_booking = 0

while True:
    tickets = int(input("Enter the no. of tickets (0 to exit): "))

    if tickets == 0:
        break

    total_booking += 1 

    if tickets > remaining_seats:
        print("Booking rejected due to not available tickets")
        rejected_booking += 1   
        continue

    valid = True

    for i in range(tickets):
        age = int(input(f"Enter the age of person {i+1}: "))
        if age < 12:
            valid = False

    if valid:
        print("Booking confirmed")
        tickets_sold += tickets
        remaining_seats -= tickets
    else:
        print("Booking rejected due to kids")
        rejected_booking += 1


print("\nFinal Report")
print("Total Booking:", total_booking)
print("Total Tickets Sold:", tickets_sold)
print("Rejected Booking:", rejected_booking)
print("Remaining Seats:", remaining_seats)