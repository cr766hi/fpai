class Hotel:
    """Manages hotel room bookings."""
    def __init__(self, name):
        self.name = name
        self.rooms = {
            101: {"type": "Single", "occupied": False},
            102: {"type": "Single", "occupied": False},
            201: {"type": "Double", "occupied": False},
            202: {"type": "Double", "occupied": False}
        }

    def check_availability(self):
        print(f"\n--- Available Rooms at {self.name} ---")
        for room_number, info in self.rooms.items():
            status = "Occupied" if info["occupied"] else "Available"
            print(f"Room {room_number} ({info['type']}): {status}")
        print("---------------------------------------\n")

    def book_room(self, room_number):
        if room_number in self.rooms:
            if not self.rooms[room_number]["occupied"]:
                self.rooms[room_number]["occupied"] = True
                print(f"Room {room_number} successfully booked.")
            else:
                print(f"Room {room_number} is already occupied.")
        else:
            print("Invalid room number.")

    def cancel_booking(self, room_number):
        if room_number in self.rooms:
            if self.rooms[room_number]["occupied"]:
                self.rooms[room_number]["occupied"] = False
                print(f"Booking for room {room_number} cancelled.")
            else:
                print(f"Room {room_number} is not currently occupied.")
        else:
            print("Invalid room number.")


if __name__ == "__main__":
    my_hotel = Hotel("Grand Python Hotel")

    # Display status
    my_hotel.check_availability()

    # Perform bookings
    my_hotel.book_room(101)
    my_hotel.book_room(201)

    # Display status again
    my_hotel.check_availability()

    # Cancel booking
    my_hotel.cancel_booking(101)