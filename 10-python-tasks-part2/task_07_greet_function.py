# task 7
def greet(name):
    # Current case: the function prints the name sent in the call.
    # Second case: remove the comment mark from the next line and the
    # input value replaces the parameter, so the name in greet("Ahmed")
    # is ignored and the program asks for a name on every call (3 times).
    # name = input("enter the name :")
    print(f"hello ,{name}! ")

greet("Ahmed")
greet("Ali")
greet("Mohamed")
