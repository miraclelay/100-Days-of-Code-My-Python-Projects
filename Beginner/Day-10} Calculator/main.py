import art
print(art.logo)
def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1 - n2
def multiply(n1, n2):
    return n1 * n2
def divide(n1, n2):
    return n1/n2
dictionary = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

answer = ""
n1=int(input("Enter the first number: "))
for symbol in dictionary:
    print(symbol)
operator=input("Enter the mathematical operator: ")
n2=int(input("Enter the second number: "))
result=dictionary[operator](n1,n2)
answer = input("Do you want to continue working with the previous result? (y/n): ")
if answer== "n":
    print(result)
while answer == "y":

    answer=input("Do you want to continue working with the previous result? (y/n): ")
    n1=result
    for symbol in dictionary:
        print(symbol)

    operator = input("Enter the mathematical operator: ")
    n2 = int(input("Enter the second number: "))
    result = dictionary[operator](n1, n2)
    print(result)