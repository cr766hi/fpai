class HotelReservationSystem:
    def __init__(self):
        self.reservations = {}

    def add_reservation(self, guest_name, room_number):
        if room_number in self.reservations:
            print("Room already reserved.")
            return

        self.reservations[room_number] = guest_name
        print("Reservation added.")

    def view_reservations(self):
        if not self.reservations:
            print("No reservations found.")
            return

        for room, guest in sorted(self.reservations.items()):
            print(f"Room {room}: {guest}")

    def cancel_reservation(self, room_number):
        if room_number not in self.reservations:
            print("Reservation not found.")
            return

        del self.reservations[room_number]
        print("Reservation canceled.")


def main():
    system = HotelReservationSystem()

    while True:
        print("\n1. Add Reservation")
        print("2. View Reservations")
        print("3. Cancel Reservation")
        print("4. Exit")

        choice = input("Choice: ")

        if choice == "1":
            guest = input("Guest name: ")
            room = input("Room number: ")
            system.add_reservation(guest, room)

        elif choice == "2":
            system.view_reservations()

        elif choice == "3":
            room = input("Room number: ")
            system.cancel_reservation(room)

        elif choice == "4":
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()