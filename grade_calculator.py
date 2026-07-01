def get_grade(marks):
    if marks >= 90:
        return "A", "Excellent! Keep shining! 🌟"
    elif marks >= 80:
        return "B", "Very Good! Keep it up! 👍"
    elif marks >= 70:
        return "C", "Good Job! You can do even better. 😊"
    elif marks >= 60:
        return "D", "Keep Practicing! 💪"
    else:
        return "F", "Don't give up. Practice makes perfect! 📚"

name = input("Enter student name: ")

while True:
    try:
        marks = int(input("Enter marks (0-100): "))
        if 0 <= marks <= 100:
            break
        print("Marks must be between 0 and 100.")
    except ValueError:
        print("Please enter a valid number.")

grade, message = get_grade(marks)

print("\n===== RESULT =====")
print(f"Student: {name}")
print(f"Marks: {marks}/100")
print(f"Grade: {grade}")
print(message)
