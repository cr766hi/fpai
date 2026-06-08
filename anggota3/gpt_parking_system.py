class ParkingLot:
    def __init__(self, total_spaces):
        self.total_spaces = total_spaces
        self.occupied_spaces = {}

    def park_vehicle(self, plate_number):
        if len(self.occupied_spaces) >= self.total_spaces:
            print("Parking lot is full.")
            return

        if plate_number in self.occupied_spaces.values():
            print("Vehicle already parked.")
            return

        for space in range(1, self.total_spaces + 1):
            if space not in self.occupied_spaces:
                self.occupied_spaces[space] = plate_number
                print(f"Vehicle parked at space {space}.")
                return

    def remove_vehicle(self, plate_number):
        for space, plate in list(self.occupied_spaces.items()):
            if plate == plate_number:
                del self.occupied_spaces[space]
                print("Vehicle removed.")
                return

        print("Vehicle not found.")

    def display_occupied_spaces(self):
        if not self.occupied_spaces:
            print("No occupied spaces.")
            return

        print("\nOccupied Spaces")
        print("-" * 25)

        for space in sorted(self.occupied_spaces):
            print(f"Space {space}: {self.occupied_spaces[space]}")


def main():
    parking_lot = ParkingLot(10)

    while True:
        print("\n1. Park Vehicle")
        print("2. Remove Vehicle")
        print("3. Display Occupied Spaces")
        print("4. Exit")

        choice = input("Choice: ")

        if choice == "1":
            parking_lot.park_vehicle(input("Plate number: ").strip())

        elif choice == "2":
            parking_lot.remove_vehicle(input("Plate number: ").strip())

        elif choice == "3":
            parking_lot.display_occupied_spaces()

        elif choice == "4":
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()