file = open("Day2-PartB.input", "r")
geography = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
program = ""
for line in file:
    program = line.strip()           
file.close()


#get color count
color_counts = dict()
for color in program:
    if color in color_counts:
        color_counts[color]+=1
    else:
        color_counts[color] = 1

location = 0
# while geography[location] != program[0]:
#     location +=1 
        
total_length = 0
while len(color_counts) > 0:
    length = 1
    location += 1

    #score by color
    color_scores = dict()
    for cl in color_counts:
        score = 1
        walker = location
    
        if walker > len(geography)-1:
            walker = 0
        while geography[walker] != cl:
            score+=1
            walker+=1
            if walker > len(geography)-1:
                walker = 0
        color_scores[cl] = score
    #sort color scores
    sorted_colors = {k: v for k, v in sorted(color_scores.items(), key=lambda item: item[1],reverse=True)}

    longest_col = [sorted_col[0] for sorted_col in sorted_colors.keys()][0]
    longest_col_walk = sorted_colors[longest_col]
    total_length+= longest_col_walk

    location += longest_col_walk-1
    if location > len(geography) -1:
        location = location - len(geography)

    if color_counts[longest_col] <= 1:
        del color_counts[longest_col]
    else:
        color_counts[longest_col] -= 1
        
        

#add highest score to end + decrement color count
#ln = check_total_length(program)
print(total_length)
