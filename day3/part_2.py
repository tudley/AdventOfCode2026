forests_one_square = [
    """
    #...#
    .....
    .....
    .....
    #...#
    """,

    """
    .#..#
    .....
    .....
    .#..#
    .....
    """,

    """
    .....
    .....
    .##..
    .##..
    .....
    """,

    """
    #.###
    .##.#
    ##.##
    .#.#.
    .##.#
    """
]

forests_two_squares = [
    """
    #..#
    .##.
    .##.
    #..#
    """,

    """
    #...#
    .....
    ..#.#
    .....
    #.#.#
    """,

    """
    #...#..
    .......
    ..#...#
    .......
    #...#..
    .......
    ..#...#
    """,

    """
    .##..
    .##.#
    .....
    #.##.
    ..##.
    """
]

forest_five_and_thirty_squares = [
    """
    #.#.#
    .....
    #.#.#
    .....
    #.#.#
    """,

    """
    #####
    #####
    #####
    #####
    #####
    """
]


from typing import List, Literal, TypeAlias
import math

type Position = Literal[".", "#"]
type Row = List[Position]
type Forest = List[Row]
type Coordinate = tuple[int, int]

#
def calculate_side_length(forest: Forest)-> int:
    side_length = len(forest)
    return side_length

def forest_string_to_2d_array(forest: str)-> Forest:
    rows: Row = forest.split("\n")
    forest: Forest = [row.strip() for row in rows if row.strip()]
    return forest

def is_tree(forest: Forest, x: int, y = int)-> bool:
    try:
        position = forest[y][x]
    # except OSError as e:
    except Exception as e:
        return False
    match position:
        case ".":
            return False
        case "#":
            return True

def all_sides_equal(p1: Coordinate, p2: Coordinate, p3: Coordinate, p4: Coordinate) -> bool:
    # is every side of equal length?
    side_1_length = math.hypot(p1, p2) 
    side_2_length = math.hypot(p2, p3)
    side_3_length = math.hypot(p3, p4)
    side_4_length = math.hypot(p4, p1)

    if side_1_length == side_2_length == side_3_length == side_4_length:
        return True
    else:
        return False

def get_angle(p1, p2) -> float:
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    radians = abs(math.atan2(dy, dx))
    return radians


def all_angles_90(p1: Coordinate, p2: Coordinate, p3: Coordinate, p4: Coordinate) -> bool:
    angle_1 = get_angle(p1, p2)
    angle_2 = get_angle(p2, p3)
    angle_3 = get_angle(p3, p4)
    angle_4 = get_angle(p4, p1)

    if angle_1 == angle_2 == angle_3 == angle_4:
        return True
    else:
        return False


def is_square(p1: Coordinate, p2: Coordinate, p3: Coordinate, p4: Coordinate) -> bool:

    # is every side of equal length?
    if all_sides_equal(p1, p2, p3, p4):
        if all_angles_90(p1, p2, p3, p4):
            return True
    return False



def find_next_tree(forest, x_start, y_start, width, height):
    try:
        for j in range(y_start, height):
            for i in range (width):
                if is_tree(forest=forest, x=i, y=j):
                    if (j > y_start) or (i > x_start):
                        return (i, j)
    except Exception as e:
        return None

def count_tree_squares(raw_forest: str) -> int:

    # Format forest into array and get dimensions
    forest: list = forest_string_to_2d_array(raw_forest)
    height = width = calculate_side_length(forest)

    # count the tree squares 
    found_squares = 0

    for j in height:
        for i in width:
            first_point = find_next_tree(forest=forest, x_start=i, y_start=j)
            second_point = find_next_tree(forest=forest, x_start=first_point[0], y_start=first_point[1])
            third_point = find_next_tree(forest=forest, x_start=second_point[0], y_start=second_point[1])
            fourth_point = find_next_tree(forest=forest, x_start=third_point[0], y_start=third_point[1])

            if not first_point and second_point and third_point and fourth_point:
                continue

            else:
                if is_square(first_point, second_point, third_point, fourth_point):
                    found_squares += 1                      
    
    return found_squares



if __name__ == "__main__":
    from input import forest
    forests_one_square_four_qty = [
    """
    #...#
    .....
    .....
    .....
    #...#
    """,

    """
    .#..#
    .....
    .....
    .#..#
    .....
    """,

    """
    .....
    .....
    .##..
    .##..
    .....
    """,

    """
    #.###
    .##.#
    ##.##
    .#.#.
    .##.#
    """
]
    forests_two_squares__four_qty = [
        """
        #..#
        .##.
        .##.
        #..#
        """,

        """
        #...#
        .....
        ..#.#
        .....
        #.#.#
        """,

        """
        #...#..
        .......
        ..#...#
        .......
        #...#..
        .......
        ..#...#
        """,

        """
        .##..
        .##.#
        .....
        #.##.
        ..##.
        """
    ]
    forest_five_and_thirty_squares_two_qty = [
        """
        #.#.#
        .....
        #.#.#
        .....
        #.#.#
        """,

        """
        #####
        #####
        #####
        #####
        #####
        """
    ]

    enhanced_forests_one_square = [

        """#...#
        .....
        .....
        .....
        #...#""",

        """.#...
        ....#
        .....
        #....
        ...#.""",

        """..#..
        .....
        #...#
        .....
        ..#..""",

        """....#..
        .......
        #......
        .......
        ......#,
        .......
        ..#....""",

    ]
    # forest = forests_one_square_four_qty[0] 
    # forest = forest_five_and_thirty_squares[1]
    forest = enhanced_forests_one_square[0]
    tree_squares = count_tree_squares(forest)
    print(tree_squares)
 