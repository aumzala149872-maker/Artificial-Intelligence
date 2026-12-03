# Q10. Rule-Based System
# Application: Weather Recommendation

weather = input("Enter weather (sunny/rainy/cold): ").lower()

if weather == "sunny":
    print("Rule: IF weather is sunny THEN carry sunglasses.")

elif weather == "rainy":
    print("Rule: IF weather is rainy THEN carry an umbrella.")

elif weather == "cold":
    print("Rule: IF weather is cold THEN wear warm clothes.")

else:
    print("No rule available for this weather.")
