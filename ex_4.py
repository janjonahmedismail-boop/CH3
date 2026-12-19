#Repeatedly ask the user for lines of text until they type 'end'. Split each line into words and add them to a single set. At the end, print all unique words sorted alphabetically and the total count of unique words.
words = set()
 
while True:
    line = input("Enter a line of text (or 'end' to stop): ")
 
    if line == "end":
        break
 
    for word in line.split():
        words.add(word)
 
print("Unique words:", sorted(words))
print("Total unique words:", len(words))
