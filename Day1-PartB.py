def track_bottom(bottom_three):
    for x in range(0,len(bottom_three)):
            if input_list[num] < bottom_three[x][1]:
                #only replace if it's the same number
                if num != bottom_three[x][0]:
                    #iterate backwards to make space for the new top 3 item
                    for y in range(len(bottom_three),-1,-1):
                        if y < len(bottom_three) -1:
                            bottom_three[y+1] = bottom_three[y]
                        if y==x:
                            break;
                bottom_three[x] = [num, input_list[num]]
                break;
    
    return bottom_three

file = open("Day1-PartA.input", "r")
input_list = {}
bottom_three = [[0,100000], [0,100000], [0,100000]]
for line in file:
    num = int(line.strip())
    if num in input_list:
        input_list[num]+=1 
    else:
        input_list[num] = 1         
file.close()

for num in input_list:
    bottom_three = track_bottom(bottom_three)

prod = 1
for top in bottom_three:
    prod *= top[0]
print(prod)
