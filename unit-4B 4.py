class AgeError(Exception):
    pass
try:
    age=int(input("enter age"))
    if  not (age < 0 and age > 100):
        raise AgeError("age should be between 1-100.")
    print("vaild age:",age)
except AgeError as a:
    print("Error:",a)    
except ValueError:
    print("age must be an integer value") 
else:
    print("valid age:",age)
finally:
    print("program completed")