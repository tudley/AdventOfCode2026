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

def forest_string_to_2d_array(forest: str)-> Forest:
    """Turn string and newlines into array of strings"""
    rows: Row = forest.split("\n")
    forest: Forest = [row.strip() for row in rows if row.strip()]
    return forest

def is_tree(forest: Forest, x: int, y = int)-> bool:
    """Return if a tree exists at the specified point"""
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
    """Is every side of equal length?"""
    side_1_length = math.dist(p1, p2) 
    side_2_length = math.dist(p2, p4) 
    side_3_length = math.dist(p4, p3) 
    side_4_length = math.dist(p3, p1) 
    if side_1_length == side_2_length == side_3_length == side_4_length:
        return True
    else:
        return False

def get_angle(p1, p2) -> float:
    """Returns the angle"""
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    radians = abs(math.atan2(dy, dx))
    return radians

def is_right_angle(a: Coordinate, b: Coordinate, c: Coordinate) -> bool:
    """Checks if the angle at corner 'b' (formed by a-b and b-c) is 90 degrees"""
    v1_x, v1_y = a[0] - b[0], a[1] - b[1]
    v2_x, v2_y = c[0] - b[0], c[1] - b[1]
    
    dot_product = (v1_x * v2_x) + (v1_y * v2_y)
    return math.isclose(dot_product, 0.0, abs_tol=1e-9)

def all_angles_90(p1: Coordinate, p2: Coordinate, p3: Coordinate, p4: Coordinate) -> bool:
    """Check all 4 corners in perimeter order: p1 -> p2 -> p4 -> p3"""
    all_angles_are_90 =  (is_right_angle(p3, p1, p2) and
            is_right_angle(p1, p2, p4) and
            is_right_angle(p2, p4, p3) and
            is_right_angle(p4, p3, p1))
    if all_angles_are_90:
        return True
    else:
        return False


def is_square(p1: Coordinate, p2: Coordinate, p3: Coordinate, p4: Coordinate) -> bool:
    """is every side of equal length?"""
    if all_sides_equal(p1, p2, p3, p4):
        if all_angles_90(p1, p2, p3, p4):
            return True
    return False

def find_next_tree(forest: Forest, x_start: int, y_start: int, width: int, height: int) -> Coordinate:
    """
    Loop the 2d array from a starting point until a tree is found
    """
    for j in range(y_start, height): # Start from the relative y axis
        if j == y_start: # if on the first line
            begin_from = x_start
        else:
            begin_from = 0
        for i in range(begin_from, width):
            if is_tree(forest, i, j):
                return (i, j)

def find_all_trees(forest):
    height = width = len(forest)
    all_trees = []
    i = j = 0
    while True:
        next_tree = find_next_tree(forest, i, j, width, height)
        if not next_tree:
            return all_trees
        all_trees.append(next_tree)
        if next_tree[0] == width - 1:
            i = 0
            j = next_tree[1] + 1
        else:
            i = next_tree[0] + 1
            j = next_tree[1]

def find_all_combinations_of_four(all_trees):
    tree_combinations: set = set()
    for t1 in range(len(all_trees)): # Loop through each tree as our first tree
        for t2 in range(t1 + 1, len(all_trees)): # Loop through each other tree for our second
            for t3 in range(t2 + 1, len(all_trees)):
                for t4 in range(t3 + 1, len(all_trees)):
                    tree_1 = all_trees[t1]
                    tree_2 = all_trees[t2]
                    tree_3 = all_trees[t3]
                    tree_4 = all_trees[t4]
                    if is_square(tree_1, tree_2, tree_3, tree_4):
                        print("Square detected: ", tree_1, tree_2, tree_3, tree_4)
                        tree_combinations.add((tree_1, tree_2, tree_3, tree_4)) 
                
    return tree_combinations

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
    enhanced_forest_5_then_thirty_squares = [
"""#.#.#
.....
#.#.#
.....
#.#.#""",

"""#####
#####
#####
#####
#####"""

    ]
    # forest = forests_one_square_four_qty[0] 
    # forest = forest_five_and_thirty_squares[1]
    # forest = enhanced_forests_one_square[3]
    forest = enhanced_forest_5_then_thirty_squares[1]
    # tree_squares = count_tree_squares(forest)

    formatted_forest = forest_string_to_2d_array(forest)
    all_trees = find_all_trees(formatted_forest)
    all_four_tree_combinations = find_all_combinations_of_four(all_trees)
    print(len(all_four_tree_combinations))
    print(len(all_trees))

 