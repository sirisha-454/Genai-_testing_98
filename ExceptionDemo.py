try:
    a=int(input("enter number 1:  "))
    b=int(input("enter number 2:  "))
    c=a/b
   
except ValueError as e:
    print("somthing went wrong, please enter a valid number ", e)
except ZeroDivisionError as e:
    print("somthing went wrong, please enter a valid number 2 (non-zero)", e)
else:
    print("division is: ",c)