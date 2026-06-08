class WeatherDataProcessor:
    """Processes daily temperature readings to calculate statistics."""
    def __init__(self):
        self.daily_temps = []

    def add_reading(self, temperature):
        """Records a new temperature reading."""
        self.daily_temps.append(float(temperature))

    def get_statistics(self):
        """Calculates average, maximum, and minimum temperatures."""
        if not self.daily_temps:
            return None
        
        avg_temp = sum(self.daily_temps) / len(self.daily_temps)
        max_temp = max(self.daily_temps)
        min_temp = min(self.daily_temps)
        
        return {
            "average": avg_temp,
            "max": max_temp,
            "min": min_temp,
            "count": len(self.daily_temps)
        }

    def display_report(self):
        """Prints the processed weather data report."""
        stats = self.get_statistics()
        print("\n--- Weather Data Report ---")
        if not stats:
            print("No data available to process.")
        else:
            print(f"Readings processed: {stats['count']}")
            print(f"Average Temp: {stats['average']:.2f}°C")
            print(f"Maximum Temp: {stats['max']:.2f}°C")
            print(f"Minimum Temp: {stats['min']:.2f}°C")
        print("---------------------------\n")


if __name__ == "__main__":
    processor = WeatherDataProcessor()

    # Demonstration
    readings = [22.5, 24.0, 19.5, 21.0, 26.5]
    for temp in readings:
        processor.add_reading(temp)

    processor.display_report()