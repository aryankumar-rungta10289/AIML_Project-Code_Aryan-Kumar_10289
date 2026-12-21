# Write a Python program to calculate the accuracy of a classifier using a confusion matrix (True Positive, True Negative, False Positive, False Negative) and display the accuracy percentage.

TP = int(input("Enter True Positive: "))
TN = int(input("Enter True Negative: "))
FP = int(input("Enter False Positive: "))
FN = int(input("Enter False Negative: "))

total = TP + TN + FP + FN

accuracy = (TP + TN) / total * 100

print("Accuracy:", accuracy, "%")
