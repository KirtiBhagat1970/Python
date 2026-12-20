#multiple  line plots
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
plt.plot(subjects,marks[0],marker="o",label="Python")
plt.plot(subjects,marks[1],marker="*",label="DSA")
plt.plot(subjects,marks[2],marker="s",label="ADBMS")
plt.plot(subjects,marks[3],marker="d",label="NT")
# plt.plot(subjects,marks[4],marker="@",label="Rohan")

plt.title("subject wise performance")
plt.xlabel("subjects")
plt.ylabel("marks")

plt.legend()
plt.grid(True)
plt.ylim(0, 100)

plt.show()