file = open("Day1-PartA.input", "r")
input_list = {}
top_three = [[0,0], [0,0], [0,0]]
for line in file:
    num = int(line.strip())
    if num in input_list:
        input_list[num]+=1 
    else:
        input_list[num] = 0
    for x in range(0,len(top_three)):
        if input_list[num] > top_three[x][1]:
            #only replace if it's the same number
            if num != top_three[x][0]:
                #iterate backwards to make space for the new top 3 item
                for y in range(len(top_three),-1,-1):
                    if y < len(top_three) -1:
                        top_three[y+1] = top_three[y]
                    if y==x:
                        break;
            top_three[x] = [num, input_list[num]]
            break;
                  
file.close()


prod = 1
for top in top_three:
    prod *= top[0]
print(prod)
