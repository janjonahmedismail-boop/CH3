#Given first = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"] and second = ["day", "day", "sday", "nesday", "rsday", "day", "urday"], concatenate them by index into a new list: ["Sunday", "Monday", ..., "Saturday"].
first = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
second = ["day", "day", "sday", "nesday", "rsday", "day", "urday"]
 
days = []
 
for i in range(len(first)):
    days.append(first[i] + second[i])
 
print(days)
