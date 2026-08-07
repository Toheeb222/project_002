name = input("What's your name: ")
# Error handling for non-numeric input
try:
    sub1 = int(input("Enter your first Subject score: "))
    sub2 = int(input("Enter your second Subject score: "))
    sub3 = int(input("Enter your third Subject score: "))
except ValueError:
    print("Please enter numbers only.")
    exit()
    
# Validate score range (0-100)
for score in (sub1, sub2, sub3):
    if not (0 <= score <= 100):   
        print("Scores must be between 0 and 100.")
        exit()
Average = (sub1 + sub2 + sub3) / 3
match Average:
    case x if 70 <= x <= 100:
        grade = "A"
    case x if 60 <= x <= 69:
        grade = "B"
    case x if 50 <= x <= 59:
        grade = "C"
    case x if 45 <= x <= 49:
        grade = "D"
    case x if 40 <= x <= 44:
        grade = "E"
    case x if x < 40:
        grade = "F"
    case _:
        grade = "Invalid" 
messages = {
                "A": "Excellent work! You're at the topof your game.",
                "B": "Great job! Keep pushing for that A.",
                "C": "Good effort! A little more focus  will take you higher.",
                "D": "You passed — but there's real room to grow. Keep at it.",
                "E": "It's close. Revisit your weak areas and try again.",
                "F": "Don't give up — every expert was once a beginner.",
                "Invalid": "Something's off with your scores — please check them."
                    }
print(f"Student: {name}")
print(f"Average Score: {round(Average,1)}")
print(f"Grade: {grade}")
print(messages[grade])