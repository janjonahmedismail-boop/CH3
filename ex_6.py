#Upgrade Exercise 4 using a dictionary where keys = words and values = how many times each word appeared. Print the results sorted by word (alphabetically), then sorted by count (frequency)!
words = {}
 
while True:
    line = input("Enter a line of text (or 'end' to stop): ")
 
    if line == "end":
        break
 
    for word in line.split():
        if word in words:
            words[word] += 1
        else:
            words[word] = 1
 
print("Sorted alphabetically:")
for word in sorted(words):
    print(word, ":", words[word])
 
print("Sorted by frequency:")
for word, count in sorted(words.items(), key=lambda x: x[1], reverse=True):
    print(word, ":", count)
