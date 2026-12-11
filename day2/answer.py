
"""
The waypoints appear in a repeating pattern of six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v). The robot starts at a red waypoint. So, the first few waypoints look like this:

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...

The robot has a program (your puzzle input) which tells it which color of waypoint to go to next. The robot always goes to the very next waypoint of the indicated color. So, if the robot were at a red waypoint, an instruction of o would cause it to travel a distance of 1 (to the waypoint directly in front of it), while an instruction of r would cause it to travel a distance of 6 before it found the next red waypoint.

For example, using ^ to mark the robot's current position, suppose the robot had a program of obbvb:

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
^ initial robot position

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
 ^ robot travels distance 1 to next orange waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
    ^ robot travels distance 3 to next blue waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
          ^ robot travels distance 6 to next blue waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
           ^ robot travels distance 1 to next violet waypoint

roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
                ^ robot travels distance 5 to next blue waypoint

After these instructions, the robot has traveled a total distance of 16.

Here are a few more examples:

    A robot with program roygbv would travel a total distance of 11.
    A robot with program vbgyor would travel a total distance of 30.
    A robot with program vvvvvv would travel a total distance of 35.

However, the robot's actual program is much longer. Starting at a red waypoint, what distance would the program cause the robot to travel?


"""

from input import programs
sequence = "roygbv"
# programs = [
# "roygbv", # 11
# "vbgyor", # 30
# "vvvvvv", # 35
# ]




# ### Array testing

# myArr = ["a", "b", "c", "d", "e"]
# print("arr[:2] = [a, b, c] = ", myArr[:2])
# print("arr[:-1] = [a, b, c, d] = ", myArr[:-1])
# print("arr[2:] = [d, e] = ", myArr[2:])
# print("arr[-1:] = [d, e] = ", myArr[-1:])


# Part 1
def count_distance(program):

    # Build the path for the longest possible journey
    path = ""
    for i in range(len(program) + 1):
        path += sequence

    # Step through the path
    current_index = 0
    destination = None
    for step in program:
        while (step != destination):#
            current_index += 1
            # print(f"Current index: {current_index}")
            destination = path[current_index]
            # print(f"Destination: {destination}")
        current_index += 1
        destination = path[current_index]
        # print(f"!!!     Stepped to: {destination}")
            
        

        
    print(f"End reached at: {current_index - 1} steps")


# count_distance(programs[0])
# count_distance(programs[1])
# count_distance(programs[2])


# Part 2

# Rearrange the order of letters so it travels the longest distance


def optimise_program(program):
    letters = {
        "r": [],
        "v": [],
        "b": [],
        "g": [],
        "y": [],
        "o": [], 
}
    for step in program:
        target = letters[step]
        target.append(step)
    arr = []
    for value in letters.values():
        arr.extend(value)
    string = "".join(arr)
    print(f"Optimised = {string}")
    return string

# programs = [
#     "vrvbvg", # Rearranged to rvvvbg,New distance of 33
#     "groovyyoyo", # 55
#     "roygbvroygbvroygbv" # 103
# ]

for program in programs:
    optimised = optimise_program(program)
    count_distance(optimised)