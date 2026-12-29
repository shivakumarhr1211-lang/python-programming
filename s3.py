names=[]
marks=[]
n=int(input("Enter the number of students: "))
for i in range(n):
    name=input("Enter the name of student : ")
    mark=int(input("Enter the marks of student : "))
    names.append(name)
    marks.append(mark)
    if mark<0 or mark>100:
        print("Invalid marks! Please enter marks between 0 and 100.")
        exit()
        
#to display the names and marks of students
print("\n----------- Student Details ---------")
for i in range(n):
    print(names[i], ":", marks[i])
total=sum(marks)
average=total/n
print("\nTotal Marks:", total)
print("Average Marks:", average)
#to find the highest and lowest marks
highest=max(marks)
lowest=min(marks)
print("\nHighest Marks:", highest)
print("Lowest Marks:", lowest)
#asending  and desending order of marks
a=sorted(marks)
d=sorted(marks, reverse=True)
print("\nMarks in Ascending Order:", a)
print("Marks in Descending Order:", d)

# count the students who were passed and failed
passed=0
failed=0
for mark in marks:
    if mark>=28:
        passed +=1
    else:
        failed +=1
print("\nNumber of Students Passed:", passed)
print("Number of Students Failed:", failed)