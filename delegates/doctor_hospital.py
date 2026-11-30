class Doctor:  # doctor class
    def check_patient(self): #doctor class method
        print("Dcotor is checking patient")
        
class Hospital:  #create hospital class
    def __init__(self,name):
        self.name=name
        self.doctor=Doctor()  # Docotor() create object and store the object in self.doctor
    
    def treat_patient(self):
        print("Hospital name:",self.name)
        print("Patient admitted")
        self.doctor.check_patient() #calls the doctor class method
        print("Treatmetn started")
        
        
h=Hospital("CT hospital")
h.treat_patient()
    