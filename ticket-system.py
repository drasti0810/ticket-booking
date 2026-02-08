ticket_price = 0
while True:
    try:
        travelers = int(input("Enter the number of travelers: "))
        if travelers <= 0:
            print("No. of travlers is:", travelers)
            continue
        break
    except ValueError:
        print("Enter valid input")
while True:
    destination = input("Enter the destination: ").strip().title()
    if destination == "Paris":
        ticket_price = 100
        break
    elif destination == "Chicago":
        ticket_price = 300
        break
    elif destination == "London":
        ticket_price = 500
        break
    else:
        print("Invalid destination")
while True:
    trip_type = input("Enter the type of trip (one-way/round-trip): ").strip().lower()
    if trip_type == "one-way":
        ticket_price = ticket_price
        break
    elif trip_type == "round-trip":
        ticket_price = 2 * ticket_price
        break
    else:
        print("Enter valid input")
final_price = ticket_price * travelers
print("Ticket cost is:", final_price)
