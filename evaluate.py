import csv


def find_type(text):
    text = text.lower()

    # risky words are checked first
    for word in ["fraud", "police", "legal", "hacked"]:
        if word in text:
            return "human"

    if "refund" in text:
        return "refund"
    elif "delivery" in text:
        return "delivery"
    elif "login" in text:
        return "account"
    else:
        return "human"


correct = 0
total = 0

with open("complaints.csv", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        total = total + 1
        answer = find_type(row["complaint"])
        expected = row["type"].strip()   # removes extra spaces

        if answer == expected:
            correct = correct + 1
        else:
            print("WRONG:", row["complaint"], "| yours:", expected, "| program:", answer)

print(correct, "out of", total)
if total > 0:
    print("Accuracy:", round(correct / total * 100), "%")