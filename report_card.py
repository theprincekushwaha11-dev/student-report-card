name = input("enter student name =")
math = int(input("enter the number of math marks ="))
english = int(input("enter the number of english marks ="))
hindi = int(input("enter the number of hindi marks ="))
subject = ["math","english","hindi"]
marks =[math,english,hindi]
total =sum(marks)
average =total/len(marks)
if average >=90:
    grade ="A"
elif average >=80:
    grade ="B"
elif average >=70:
    grade ="C"
elif average >=60:
    grade ="D"
else:
    grade ="F"
print("\n==================report card========================")
print("name =",name)
print("subject =",subject)
print("marks =",marks)
print("total =",total)
print("average =",round(average,2))
print("grade =",grade)
print("\n====================================================")

if grade =="A":
    print("excellent!🌟")
elif grade =="B":
    print("good job!👍")
elif grade =="C":
    print("keep it up!💪")
elif grade =="D":
    print("you can do better!📚")
else:
    print("failed, try again!❌")