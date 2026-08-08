name=input("What's your name:")
# Error Handling when the user enter value other thsn number
# try:
#         sub1=int(input("Enter your first Subject score:"))
#         sub2=int(input("Enter your second Subject score:"))
#         sub3=int(input("Enter your third Subject score:"))
# except ValueError:
#         print("Please enter number only")
#         exit()

# Average= (sub1+sub2+sub3)/3


# ...............................
# Alternativ if i feel like adding
# nums= [sub1,sub2,sub3]
# Average=sum(nums)/len(nums)
# ................................
# Alternative if the number of subject is not specified
sub=[]
num=int(input("How many subjects:"))

for i in range(num):
    score = float(input(f"Enter subject{i+1}: "))
    sub.append(score)

Average = sum(sub) / len(sub)

# ..........................................
match Average:
    case x if 70 <= Average <=100:
        print(f"Student : {name}")
        print(f"Average Score: {round(Average,1)}")
        print("Grade: A")
    case x if 60 <= Average <=69:
        print(f"Student : {name}")
        print(f"Average Score: {round(Average,1)}")
        print("Grade: B")
    case x if 50 <= Average <=59:
        print(f"Student : {name}")
        print(f"Average Score: {round(Average,1)}")
        print("Grade: C")
    case x if 45 <= Average <=49:
        print(f"Student : {name}")
        print(f"Average Score: {round(Average,1)}")
        print("Grade: D")
    case x if 40 <= Average <=44:
        print(f"Student : {name}")
        print(f"Average Score: {round(Average,1)}")
        print("Grade: E")
                    

    case x if Average < 40:
        print(f"Student : {name}")
        print(f"Average Score: {round(Average,1)}")
        print("Grade: F")

     #     bonus challenge
    case x_ :
        print("Invalid score!")
        exit()
print("Excelllent Work!")