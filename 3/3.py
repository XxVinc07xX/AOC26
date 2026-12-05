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


def check_square2(map, i, j, k, l):
    off_x = k - i
    off_y = l - j
    low_left = (i + off_y, j - off_x)
    low_right = (k + off_y, l - off_x)

    if in_map(map, low_left[0], low_left[1]) and map[low_left[0]][low_left[1]] == "#":
        if in_map(map, low_right[0], low_right[1]) and map[low_right[0]][low_right[1]] == "#":
            #print((i,j), (k,l))
            #print(low_left, low_right)
            return True

    return False

res = 0

for i in range(len(map[0])):
    for j in range(len(map)):
        if map[i][j] == "#":
            #print(i,j)
            for k in range(i,len(map[0])):
                for l in range(j+1, len(map)):
                    #print('-',k,l)
                    if map[k][l] == "#":
                        #print(k,l)
                        tmp = check_square2(map, i, j, k, l)
                        if tmp:
                            res += 1

print(res)