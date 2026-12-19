#Create a loop asking the user to enter a number until they type 'end'. Store each number in a list. When finished, print the list on line 1 and the sum of its elements on line 2.
numbers = []
 
while True:
    num = input("Enter a number (or 'end' to stop): ")
 
    if num == "end":
        break
 
    numbers.append(float(num))
 
print(numbers)
print(sum(numbers))
