# FareCalc Travel Optimizer for CityCab
rates = {
    'Economy': 10,
    'Premium': 18,
    'SUV': 25
}

def calculate_fare(km, vehicle_type, hour):
    """
    Calculate the final fare based on distance, vehicle type, and hour.
    Applies surge pricing between 17-20 hours (5 PM - 8 PM).
    """
    # Check if vehicle type is valid
    if vehicle_type not in rates:
        return "Service Not Available"
    
    base_fare = km * rates[vehicle_type]
    surge_multiplier = 1.5 if 17 <= hour <= 20 else 1.0
    final_price = base_fare * surge_multiplier
    
    return final_price

def main():
    print("Welcome to CityCab Fare Calculator!")
    
    try:
        km = float(input("Enter the distance in km: "))
        vehicle_type = input("Enter vehicle type (Economy/Premium/SUV): ").strip()
        hour = int(input("Enter the hour of day (0-23): "))
        
        if not (0 <= hour <= 23):
            print("Invalid hour. Please enter a value between 0 and 23.")
            return
        
        # Calculate fare
        result = calculate_fare(km, vehicle_type, hour)
        
        if isinstance(result, str):
            print(result)
        else:
            # Print formatted receipt
            print("\n" + "="*30)
            print("CITYCAB PRICE RECEIPT")
            print("="*30)
            print(f"Distance: {km} km")
            print(f"Vehicle Type: {vehicle_type}")
            print(f"Hour: {hour}:00")
            surge = "Yes (1.5x)" if 17 <= hour <= 20 else "No"
            print(f"Surge Pricing: {surge}")
            print(f"Total Fare: ${result:.2f}")
            print("="*30)
    
    except ValueError:
        print("Invalid input. Please enter numeric values for distance and hour.")

if __name__ == "__main__":
    main()