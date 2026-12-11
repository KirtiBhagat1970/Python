#create two dimensional array
#column as subject and row as student
import numpy as np

marks=np.array([[78,85,94,82],
               [90,67,45,12],
               [38,37,19,23],
               [28,45,34,92]])

# print(marks)

#array properties
print(marks.ndim)  #dimension
print(marks.shape) #rows and column
print(marks.size)  #elements

#array creation function
print(np.zeros((3,3)))
print(np.ones((2,5)))
print(np.arange(1,11))
print(np.linspace(0,100,5))

#indexing and slicing
print(marks[0])  #marks of first student
print(marks[:,0]) #marks of first subject
print(marks[1,2]) #marks of second student third subject
print(marks[0,2]) #marks of first two student

#mathematical operations on array
print(marks+5)
print(marks*2)
print(marks-10)
print(marks/5)


#aggregation function'
print(marks.sum())
print(marks.mean())
print(marks.min())
print(marks.max())

# axis operations
print(marks.mean(axis=0)) #subject wise average
print(marks.mean(axis=1)) #student wise average
