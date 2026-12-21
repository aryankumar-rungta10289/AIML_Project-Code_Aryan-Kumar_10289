# 3Write a Python program to implement a probabilistic model that predicts weather conditions based on humidity and temperature observations.

humidity = float(input("Enter humidity: "))
temperature = float(input("Enter temperature: "))

if humidity >= 70 and temperature <= 25:
    print("Weather Condition: Rainy")
    print("Probability: High")

elif humidity >= 50 and temperature <= 30:
    print("Weather Condition: Cloudy")
    print("Probability: Medium")

else:
    print("Weather Condition: Sunny")
    print("Probability: High")
