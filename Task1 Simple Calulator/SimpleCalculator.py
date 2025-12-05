def add(a,b):
    print(a+b)
def sub(a,b):
    print(a-b)
def mult(a,b):
    print(a*b)
def div(a,b):
    if b==0:
        print("the number can't be calculated ")
    print(a/b)

if __name__ == "__main__":
    print("1.Add\n2.subtract\n3.multiply\n4.divide\n")
    c = int(input("Enter the Choice "))
    a = int(input("Enter the number "))
    b = int(input("Enter the second number "))
    if c==1:
        add(a,b)
    if c==2:
        sub(a,b)
    if c==3:
        mult(a,b)
    if c==4:
        div(a,b)

    
