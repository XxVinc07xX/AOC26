input = open("8.txt", 'r')
lines = input.readlines()

for i in range(len(lines)):
    tmp = lines[i].split()
    if i == 0:
        seed = tmp[1]
    elif i == 1:
        start = int(tmp[2])
    else:
        length = int(tmp[2])

#print(seed, start, length)

cur = seed

iter = 0
while(len(cur) <= start + length):
    cur += cur[iter:iter+iter+1][::-1]
    #print(cur)
    iter += 1

print(cur[start-1:start+length-1])