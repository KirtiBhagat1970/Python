#operator overloading
class Student:
    def __init__(self,s_name,sub_mark1,sub_mark2):
        self.s_name=s_name
        self.sub_mark1=sub_mark1
        self.sub_mark2=sub_mark2
    
    #__add__ magic method
    #this method is automatically call when we use _ operator between 2 objects
    def __add__(self,other): #self refers to s1 objet,and other refers to s2 object
        total1=self.sub_mark1+other.sub_mark1
        total2=self.sub_mark2+other.sub_mark2
        return(total1,total2)
    
    
s1=Student("Kirti",99,98)     
s2=Student("Anuja",92,91) 
result=s1+s2

print("total subjext 1 marks:",result[0])
print("total subjext 2 marks:",result[1])


# + operator is uswed to add numbers
# but we want to add 2 objects then we use operator overloading 
# __add__ is a magic method in operator overloading  