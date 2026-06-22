def analyze_result(name,roll,marks):  
    total = sum(marks)
    average = total /5
    print("student name :",name)
    print("marks:",marks)
    print("total marks :",total)
    print("average :",average)
    if average >= 90 :
       print("grade A")
    elif average >= 75 :
        print("grade B")
    elif average >= 60 :
        print("grade  C")
    elif average >= 40 :
        print("grade  D")
    else :
        print("fail") 
    print(" subjects that are less than 40 :")
    for i in range(5) :
        if marks[i] < 40 :
           print(f"subject {i+1}")
name = input("enter student name:")

roll = int(input("enter the roll no :"))
marks = []
for i in range(5) :

    subject = float(input(f"enter marks of subject {i+1} :"))
    marks.append(subject)
analyze_result(name,roll,marks)
