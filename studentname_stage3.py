

listofInput = input('Input:').split(",")
print(listofInput)
mark1 = int(listofInput[1])
mark2 = int(listofInput[2])
mark3 = int(listofInput[-1])
print("output:")
print(listofInput[0])
total = mark1+mark2+mark3
percentage = round((total/300)*100)
print(f"Total: {total}/300")
print(f"percentage: {percentage}%")
if percentage>=75:
    print("Grade A")
elif percentage>=60:
    print("Grade B")
elif percentage>=40:
    print("Grade C")
else:
    print("Grade F")

