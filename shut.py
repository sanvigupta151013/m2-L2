def shut_down(n):
    
    if n == "yes":
        print("Shutting down...")
    elif n == "no":
        print("shut down aborted.")
    else:
        print("sorry.")

shut_down(input("enter yes, no or anything else: "))