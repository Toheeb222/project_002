name = input("What's your name: ")
# Error handling for n-numeric input
sub=[]
try:
    num=int(input("How many subjects:"))
    if num<=0:
        print("Please enter a positive number of  subjects")
        exit()
    for i in range(num):
        score = float(input(f"Enter subject{i+1}: "))
        if not (0<= score <=100):
                print ("Score must be between 0 and 100")
                exit()
    sub.append(score)
except ValueError:
    print("Please enter numbers only.")
    exit()

Average = sum(sub) / len(sub)

match Average:
    case x if x>=70:
        grade = "A"
    case x if x>=60:
        grade = "B"
    case x if x>=50:
        grade = "C"
    case x if x>=45:
        grade = "D"
    case x if x>=40:
        grade = "E"
    case x if x >=0:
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