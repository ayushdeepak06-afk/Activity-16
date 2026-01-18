def shutdown(userinput):
    if userinput=="yes":
        print("Shutting down...")
    elif userinput=="no":
        print("Abort shut down...")
    else:
        print("sorry")

userinput=input("Enter your choice")
shutdown(userinput)

