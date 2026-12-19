#Loop asking the user for numbers until they type 'end'. Add each number to a set. If the number is already in the set, increment a duplicate counter instead. Print the final set and how many duplicates were skipped.
numbers = set()
duplicates = 0
 
while True:
    num = input("Enter a number (or 'end' to stop): ")
 
    if num == "end":
        break
 
    num = float(num)
 
    if num in numbers:
        duplicates += 1
    else:
        numbers.add(num)
 
print("Final set:", numbers)
print("Duplicates skipped:", duplicates)
