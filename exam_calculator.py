total = 0
for number in range (1, 4):
    score = int(input ("What is your score? "))
    total = total + score
print("Total:", total)
average = total/3
print("Average:", average)
if average >= 90:
    print("Result: Excellent")
elif average >= 50:
    print("Result: Pass")
else:
    print("Result: Fail")