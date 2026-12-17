# Write a program to accept marks of 6 students and display them in a sorted manner.

std_marks=[]
std1_marks=int(input("enter std1 marks="))
std_marks.append(std1_marks)
std2_marks=int(input("enter std2 marks="))
std_marks.append(std2_marks)
std3_marks=int(input("enter std3 marks="))
std_marks.append(std3_marks)
std4_marks=int(input("enter std4 marks="))
std_marks.append(std4_marks)
std5_marks=int(input("enter std5 marks="))
std_marks.append(std5_marks)

std_marks.sort()
print(std_marks)