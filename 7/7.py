input = open("7.txt", 'r')
lines = input.readlines()

def find_line(library, to_find):
    for line in library:
        if line[0] == to_find:
            return line

    return None

def get_coordinates(library, point):
    line = find_line(library, point)

    if line[2] == "at":
        x, y = line[3].split(",")
        return int(x), int(y)

    elif line[2] == "between":
        x1, y1 = get_coordinates(library, line[3])
        x2, y2 = get_coordinates(library, line[5])

        return (x1 + x2) // 2, (y1 + y2) // 2

    else:
        x, y = line[2].split(",")
        ref_x, ref_y = get_coordinates(library, line[4])

        return ref_x + int(x), ref_y + int(y)

library = []

for line in lines:
    line = line.strip()
    line = line.split()
    library.append(line)

print(get_coordinates(library, "X"))
