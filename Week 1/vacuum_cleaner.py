# Program 2: Vacuum Cleaner Agent

def vacuum_cleaner(room_a, room_b, location):

    rooms = {"A": room_a, "B": room_b}

    print("\nInitial State:")
    print(rooms)

    while "Dirty" in rooms.values():

        print("\nAgent is in Room", location)

        if rooms[location] == "Dirty":
            print("Action: SUCK")
            rooms[location] = "Clean"

        if "Dirty" in rooms.values():
            if location == "A":
                print("Action: Move Right")
                location = "B"
            else:
                print("Action: Move Left")
                location = "A"

    print("\nFinal State:")
    print(rooms)
    print("Both rooms are clean.")


def main():

    a = input("Enter Room A status (Dirty/Clean): ").capitalize()
    b = input("Enter Room B status (Dirty/Clean): ").capitalize()

    if a not in ["Dirty", "Clean"] or b not in ["Dirty", "Clean"]:
        print("Invalid room status.")
        return

    location = input("Enter starting location (A/B): ").upper()

    if location not in ["A", "B"]:
        print("Invalid location.")
        return

    vacuum_cleaner(a, b, location)


if __name__ == "__main__":
    main()