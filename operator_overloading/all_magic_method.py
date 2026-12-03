class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    
    def __add__(self,other):
        return self.salary+other.salary
    
    def __sub__(self,other):
        return self.salary-other.salary
    
    def __mul__(self,other):
        return self.salary*other.salary
        
    def __truediv__(self,other):
        return self.salary/other
    
    def __len__(self):
        return len(self.name)
    
e1=Employee("Kirti",100000)
e2=Employee("anuja",50000)

sal_add=e1+e2
print("salary addition of both employee:",sal_add)

sal_sub=e1-e2
print("salary substraction of both employee:",sal_sub)

sal_mul=e1*e2
print("salary multiplication of both employee:",sal_mul)

print("Half salary:",e1/2)

print("Length of name:",len(e1))
