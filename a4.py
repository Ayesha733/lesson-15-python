def display(x,y,z):
    global cal 
    cal=x+((y/100)**z)
    return cal


x=int(input("Enter the value of x:"))
y=int(input("Enter the value of y:"))
z=int(input("Enter the value of z:"))
print("Result:", display(x,y,z))