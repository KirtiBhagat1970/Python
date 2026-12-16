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
plt.bar(
    subjects,
    sub_avg,
    color=["red","blue","orange","green","pink"]
    
)
plt.title("subject wise average")
plt.xlabel("subjects")
plt.ylabel("Average marks")

plt.ylim(0, 100)
plt.grid(False)
plt.show()