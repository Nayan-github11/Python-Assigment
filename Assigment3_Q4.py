#Write functon that does not return anything but prints a message
#Explain default return value of such function 

def greetings():
    print("Hello world!")

result = greetings()                # Hello World

print("Return Value: ",  result)    # Return Value : None


# The default return vau of such function will is always 'None', its special built-in object(NoneType)
# Every python program mush return some value, 
#if there is no return value then python itself adds return None at end of function 
