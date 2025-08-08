Sub1 =  int(input("Enter marks for subject 1: "))
Sub2 =  int(input("Enter marks for subject 2: "))
Sub3 =  int(input("Enter marks for subject 3: "))
Sub4 =  int(input("Enter marks for subject 4: "))
Sub5 =  int(input("Enter marks for subject 5: "))
average = (Sub1 + Sub2 + Sub3 + Sub4 + Sub5) / 5
print(average)
if average >=80 and average <=100:
    print ("Grade A")
elif average >= 70 and average <=79:
    print ("Grade B")
elif average >= 60 and average <=69:
    print ("Grade C")
elif average >= 50 and average <=59:
    print ("Grade D")
else:
    print ("Fail")
