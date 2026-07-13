def max_two(n1,n2):
    if n1>n2:
        return n1
    return n2
def max_three(n1,n2,n3):
    max_twoo = max_two(n1,n2)
    max_threee = max_two(max_twoo,n3)
    return max_threee
print("Welcome to comparing three numbers")
num1 = int(input("Please enter your first number : "))
num2 = int(input("Please enter your second number : "))
num3 = int(input("Please enter your third number : "))
print("Your biggest number is",max_three(num1,num2,num3))
print("Thankyou for using our program")
