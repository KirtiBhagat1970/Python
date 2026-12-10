# Q2. Hospital Patient Management System (Moderate – 7 Marks)
# Create a Python program to manage patient registration and consultation using multithreading.
# 1.
# Create a class named Patient with:
# Patient ID
# Patient Name
# Disease Name
# 2.Create two threads:
# Registration Thread
# Consultation Thread
# 3.The Registration Thread should display patient details.
# 4.The Consultation Thread should display consultation status.
# 5.Handle the following exceptions:
# Patient ID should be numeric.
# Patient Name should not be empty.
# Disease Name should not be empty.

import threading  #import threading module
class Patient:
    
    def __init__(self,patient_id,name,disease):   #create construcotr to initialize variables
        self.patient_id=patient_id
        self.name=name
        self.disease=disease

    def patient_details(self):        #display patient details
        print("\nPatient id:",self.patient_id)
        print("Patient name:",self.name)
        print("Patient disease:",self.disease)
 
    def consulation(self):            #display consulation details
        print("\npatient consulation started")
        print("patient name:",self.name)
        print("patient consulation completed")

try:

    p_id=input("enter patient id:") 

    if not p_id.isdigit():         # if patient id contains character or special characters it raise error
        raise ValueError("Patient ID should be numeric.")

    name=input("Enter patient name:")

    if name=="":          #if name is empty it raise error
        raise ValueError("Patient Name should not be empty.")

    disease=input("Enter a disease:")

    if disease=="":
        raise ValueError("Disease Name should not be empty.")

    p=Patient(p_id,name,disease)   #create object of patient class


    #create two threads
    registration=threading.Thread(target=p.patient_details)  # create thread object to run patient_details function
    consultation=threading.Thread(target=p.consulation)      # create thread object to run consulation details function
    
    registration.start()   #thread started
    consultation.start()

    registration.join()
    consultation.join()

except ValueError as e:  #if error occurs it gives message
    print("Error:",e)
    