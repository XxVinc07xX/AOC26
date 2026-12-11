input = open("11.txt", 'r')
lines = input.readlines()

acc = 2026

for line in lines:
    line = line.strip().split()
    #print(line)

    #condition
    if len(line) > 5 and line[5] == "if":
        if line[2] == "acc":
            first = acc
            sec = int(line[4])
        else:
            first = int(line[2])
            sec = acc
        if line[-2] == "<":
            if acc < int(line[-1]):
                if line[3] == "+":
                    acc = first + sec
                else:
                    acc = first - sec
        else:
            if acc > int(line[-1]):
                if line[3] == "+":
                    acc = first + sec
                else:
                    acc = first - sec


    #assignment
    else:
        if line[2] == "acc":
            first = acc
            sec = int(line[4])
        else:
            first = int(line[2])
            sec = acc

        if line[3] == "+":
            acc = first + sec
        else:
            acc = first - sec


print(acc)

        
