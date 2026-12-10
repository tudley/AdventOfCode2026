from input import program
program = "roygbv"

p = "roygbv"

path = ""
for i in range(len(program) + 1):
    path += p

current_index = 0
for step in program:
    for waypoint in path[current_index:]:

        # print(path)
        # print(program)
