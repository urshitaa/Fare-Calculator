Core Python: The FareCalc Travel Optimizer
Business Case: A ride-sharing startup, CityCab, needs a backend script to calculate fares.
The fare ist flat; it changes based on the time of day (Peak Hours) and the type of vehicle requested.
Problem Statement
Write a script that calculates the final  Ride Estimate based on distance, vehicle type, and a Surge Pricing multiplier.
Student Tasks:
Dictionary Mapping: Store rates in a dictionary: {Economy: 10; Premium: 18,SUV:
25} (rates per km).
Surge Logic: Ask the user for the Hour of Day (0-23). If the hour is between 17 and 20
(5 PM - 8 PM), apply a 1.5x Surge Multiplier to the total.
Function Definition: Create a function calculate_fare(km, type, hour) that returns the final price.
Error Handling: If the user enters a vehicle type not in your dictionary, use a try-exceptblock or an if-in check to provide a Service Not Available message.
Deliverable: A .py script that takes user input and prints a formatted Price Receipt.