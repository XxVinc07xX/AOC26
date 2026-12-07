from itertools import product

input = open("5.txt", 'r')
lines = input.readlines()

line = lines[0].split(" ")

for i in range(len(line)):
    line[i] = line[i][1:-1]

print(line)

present = []

res = [
    perm
    for r in range(1,4)
    for perm in product(line, repeat=r)
]

#print(res)

out = 0

for i in range(len(res)):
    #print(res[i])
    tmp = 0
    for j in range(len(res[i])):
        if res[i][j] == "oct":
            tmp = int(oct(tmp)[2:])
        elif res[i][j] == "bksp":
            tmp = str(tmp)
            if len(tmp) == 1:
                 tmp = 0
            else:
                tmp = int(tmp[:-1])
        elif res[i][j][0] == "*":
            tmp *= int(res[i][j][1:])
        elif res[i][j][0] == "/":
            tmp = tmp // int(res[i][j][1:])

        elif len(res[i][j]) == 1:
                    tmp = str(tmp)
                    tmp += res[i][j]
                    tmp = int(tmp)
        elif res[i][j][1] == "-":
            tmp = str(tmp)
            tmp_l = list(tmp)
            for k in range(len(tmp_l)):
                if tmp_l[k] == res[i][j][0]:
                    tmp_l[k] = res[i][j][3]
            tmp = ''.join(tmp_l)
            tmp = int(tmp)

    if tmp not in present:
        present.append(tmp)
        #print(present)
        out += tmp

print(sorted(present))
print(out)

