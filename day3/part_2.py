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


from typing import List, Literal, TypeAlias, TypedDict, Dict
import math

type Position = Literal[".", "#"]
type Row = List[Position]
type Forest = List[Row]
type Coordinate = tuple[int, int]
class Line(TypedDict):
    vector: tuple[int, int]
    magnitude: int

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

def dot_product(l1: Line, l2: Line) -> int:
    return (l1["vector"][0] * l2["vector"][0]) + (l1["vector"][1] * l2["vector"][1])

def subtract_vectors(v1: Coordinate, v2: Coordinate) -> Coordinate:
    return (v1[0] - v2[0], v1[1] - v2[1])

def get_magnitude(p1: Coordinate, p2: Coordinate)-> int:
    dx, dy = p1[0] - p2[0], p1[1] - p2[1]
    mag = dx**2 + dy**2
    return mag

def make_line(p1: Coordinate, p2: Coordinate) -> Line:
    vector = subtract_vectors(p2, p1)
    magnitude = get_magnitude(p1, p2)
    return {
        "vector": vector,
        "magnitude": magnitude 
    }

def find_all_connecting_lines(
        # p1: Coordinate, p2: Coordinate, p3: Coordinate, p4: Coordinate,
        points: tuple[Coordinate, Coordinate, Coordinate, Coordinate]
        ) -> list[Line]:


    lines = []
    for i in range(len(points)):
        for j in range(i+1, len(points)):
            if not points[j]:
                continue
            line = make_line(points[i], points[j])
            lines.append(line)
    
    sorted_lines = sorted(lines, key=lambda line: line["magnitude"])
    return sorted_lines


def verify_angles(lines: List[Line]):

    perpendicular_angles = 0
    for i in range(4):
        for j in range(i+1, 4):
            angle = dot_product(lines[i], lines[j])
            if angle == 0:
                perpendicular_angles += 1

    if perpendicular_angles == 4:
        return True
    else:
        return False


def verify_line_lengths(lines: list[Line]):

    # First four magnitudes must be equal
    if all(line["magnitude"] == lines[0]["magnitude"] for line in lines[:4]):

        # Last two magnitudes must be equal
        if lines[4]["magnitude"] == lines[5]["magnitude"]:
            return True

    return False



def is_square(p1: Coordinate, p2: Coordinate, p3: Coordinate, p4: Coordinate) -> bool:
    """is every side of equal length?"""
    print(f"Checking square: {p1}, {p2}, {p3}, {p4}")
    lines = find_all_connecting_lines([p1, p2, p3, p4])
    if verify_line_lengths(lines):
        if verify_angles(lines):
            return True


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
    height = len(forest)
    width = len(forest[0])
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

def find_squares(all_trees):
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
    enhanced_forest_6_5_then_196_squares = [
"""#.#.#
.....
#.#.#
.....
#.#.#""",

"""#.###
.##.#
##.##
.#.#.
.##.#""",

"""#######
#######
#######
#######
#######
#######
#######"""

    ]
    # forest = forests_one_square_four_qty[0] 
    # forest = forest_five_and_thirty_squares[1]
    # forest = enhanced_forests_one_square[2]
    # forest = enhanced_forest_6_5_then_196_squares[2]
    

    formatted_forest = forest_string_to_2d_array(forest)
    all_trees = find_all_trees(formatted_forest)
    all_four_tree_combinations = find_squares(all_trees)
    print(len(all_four_tree_combinations))


 