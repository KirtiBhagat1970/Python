import numpy as np

students=np.array(["Kirti","Janhavi","nandini","durva","mayuri"])
marks=np.array([[90,98,89,89,90],
               [60,68,29,59,80],
               [40,58,89,19,40],
               [30,48,29,89,30],
               [70,91,83,87,20]])
print(students)

sub_avg=marks.mean(axis=0)
print(sub_avg)

stud_avg=marks.mean(axis=1)
print(stud_avg)

#subject wise average
at_risk=students[stud_avg < 65]
print(at_risk)

#number of failed students
failed=(marks < 40).sum(axis=1)
print(failed)

#highest marks of student
highest=marks.max(axis=1)
print(highest)

# identify students sscoring above 75% on average
top_stud=students[stud_avg  > 75]
print("students scoring above 75% are:",top_stud)

lowest=marks.min(axis=1)
print(lowest)

#count student how fail in each subject
failed_count=(marks < 40).sum(axis=0)
print(failed_count)

