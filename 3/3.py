input = open("3.txt", 'r')
lines = input.readlines()

map = [line.strip() for line in lines]

#print(map)

def in_map(map, i, j):
    if i >= 0 and i < len(map[0]) and j >= 0 and i < len(map):
        return True
    return False

def check_square(map, i, j, k):
    side = k - j
    if in_map(map, i + side, j) and map[i + side][j] == "#":
        if in_map(map, i + side, k) and map[i + side][k] == "#":
            return True

res = 0

for i in range(len(map[0])):
    for j in range(len(map)):
        if map[i][j] == "#":
            for k in range(j+1, len(map[0])):
                if map[i][k] == "#":
                    tmp = check_square(map, i, j, k)
                    if tmp:
                        #print((i,j), (i,k))
                        res += 1

print(res)