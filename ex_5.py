#Create a dictionary mapping digits '0'–'9' to words ('zero', 'one', 'two', ..., 'nine'). Ask the user to enter a number (e.g., 1437) and print its words on one line (one four three seven).
digits = {
    '0': 'zero',
    '1': 'one',
    '2': 'two',
    '3': 'three',
    '4': 'four',
    '5': 'five',
    '6': 'six',
    '7': 'seven',
    '8': 'eight',
    '9': 'nine'
}
 
number = input("Enter a number: ")
 
for digit in number:
    print(digits[digit], end=" ")
