class ParkingSystem:
    """Manages parking spots for different vehicle types."""
    def __init__(self, big, medium, small):
        self.spots = {
            1: big,    # Big
            2: medium, # Medium
            3: small   # Small
        }

    def park_vehicle(self, car_type):
        """Attempts to park a vehicle of a specific type (1, 2, or 3)."""
        if self.spots.get(car_type, 0) > 0:
            self.spots[car_type] -= 1
            print(f"Vehicle of type {car_type} parked successfully.")
            return True
        else:
            print(f"No spots available for vehicle type {car_type}.")
            return False

    def status(self):
        """Displays current available spots."""
        print("\n--- Current Parking Status ---")
        print(f"Big Spots: {self.spots[1]} | Medium Spots: {self.spots[2]} | Small Spots: {self.spots[3]}")
        print("------------------------------\n")


if __name__ == "__main__":
    # Initialize with 1 big, 1 medium, and 0 small spots
    parking = ParkingSystem(1, 1, 0)

    # Test cases
    parking.status()
    
    parking.park_vehicle(1) # Should succeed
    parking.park_vehicle(2) # Should succeed
    parking.park_vehicle(3) # Should fail
    parking.park_vehicle(1) # Should fail
    
    parking.status()