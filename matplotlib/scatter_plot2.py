#scatter plot 2
import numpy as np
import matplotlib.pyplot as plt

#student Names

studetns=np.array(["Charu","Bharat","Swara","Ashish","Rohan"])

marks=np.array([
    [78,85,94,82],
    [89,35,28,34],
    [78,85,94,82],
    [78,45,99,32],
    [58,75,54,22]
])

subjects=np.array(["Python","DSA","ADBMS","NT"])

print(marks)
print(subjects)

sub_avg=marks.mean(axis=0)

stud_avg=marks.mean(axis=1)
study_hrs=np.array([1,2,3,4,5,6,7])
stud_marks=np.array([40,78,56,85,60,96,74])
plt.scatter(study_hrs,stud_marks,color="green")
plt.title("study hours vs Marks")
plt.xlabel("Study hours")
plt.ylabel("Marks")
plt.grid(True)
plt.show()