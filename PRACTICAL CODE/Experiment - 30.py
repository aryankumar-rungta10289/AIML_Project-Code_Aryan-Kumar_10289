# Write a Python program to implement a simple distance-based or rule-based classification algorithm for a Loan Approval system and evaluate it using precision, recall, and F1-score.


from sklearn.metrics import precision_score, recall_score, f1_score

# Sample loan applicant data
data = [
    [25000, 750, 3],
    [15000, 650, 1],
    [40000, 800, 5],
    [12000, 550, 1],
    [30000, 720, 4],
    [18000, 600, 2]
]

actual = [1, 0, 1, 0, 1, 0]
predicted = []

# Rule-based classification
for income, credit_score, experience in data:
    if income >= 20000 and credit_score >= 700:
        predicted.append(1)
    else:
        predicted.append(0)

# Evaluation metrics
precision = precision_score(actual, predicted)
recall = recall_score(actual, predicted)
f1 = f1_score(actual, predicted)

print("Actual Results:", actual)
print("Predicted Results:", predicted)
print("Precision:", precision)
print("Recall:", recall)
print("F1-Score:", f1)
