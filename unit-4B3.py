try:
    text=input("enter a number")
    number=int(text)
except ValueError:
    print("That is not a valid integer.")
else:
    print("square:",number*number)
finally:
    print("program finished")     
 