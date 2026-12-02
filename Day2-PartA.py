file = open("Day2-PartA.input", "r")
geography = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
program = ""
for line in file:
    program = line.strip()           
file.close()

location = 0
total_length = 0
for entry in program:
    length = 1
    location += 1
    if location > len(geography)-1:
        location = 0
    while geography[location] != entry:
        location += 1
        length += 1
        if location > len(geography)-1:
            location = 0
    total_length += length


print(total_length)
