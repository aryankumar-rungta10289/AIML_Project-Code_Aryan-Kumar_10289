# Experiment 21: Write a Python program to handle uncertain reasoning by assigning and calculating confidence factors/probability weights to rule-based outcomes.


# Uncertain Reasoning using Confidence Factors

rules = {
    "Rain": 0.9,
    "Cloudy": 0.7,
    "Sunny": 0.4
}

print("Weather Prediction System")

for condition, confidence in rules.items():
    print(condition, ":", confidence * 100, "%")

best_result = max(rules, key=rules.get)

print("\nMost probable condition:", best_result)
print("Confidence Level:", rules[best_result] * 100, "%")
