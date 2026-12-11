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

def bottom_corner_trees_exist(forest: Forest, row_of_top_trees: int, top_left_tree_col: int, top_right_tree_col: int)-> bool:
    
    # Calculate which row to look in 
    side_length = top_right_tree_col - top_left_tree_col
    target_row = row_of_top_trees + side_length

    # Check both corner positions
    bottom_left_corner_tree = is_tree(forest, target_row, top_right_tree_col)
    bottom_right_corner_tree = is_tree(forest, target_row, top_left_tree_col)
    
    # Return existence of trees
    if bottom_left_corner_tree and bottom_right_corner_tree:
        return True
    else:
        return False

def calculate_offset_side_length(
        top_left_x, 
        top_left_y, 
        top_right_x, 
        top_right_y
    ) -> int

    return math.hypot((top_left_x, top_left_y), (top_right_x, top_right_y))

def bottom_corner_trees_exist_extra_planes(
        forest: Forest, 
        top_left_x: int,
        top_lefty_y: int,
        top_right_x: int,
        top_right_y: int
):
    # work out offset/plane
    x_offset = 
    y_offset = 
    side_length = calculate_offset_side_length(top_left_x, top_lefty_y, top_right_x, top_right_y)

    
def find_tree_squares(forest: Forest, row: int, col: int, width: int,) -> int:
    tree_squares_found = 0
    # Consider each subsequent entry in the row
    for i in range(col + 1, width): # Look for more trees in the remainder of the row
        if is_tree(forest, row, i): # if a tree is located
            if bottom_corner_trees_exist(forest, row, col, i):
                tree_squares_found += 1
    return tree_squares_found

def find_tree_squares_multiple_planes(forest: Forest, row: int, col: int, width: int, height: int) -> int:
    tree_squares_found = 0
    # Consider each subsequent entry in the row
    for j in range(height):
        for i in range(width): # Look for more trees in the remainder of the row
            if not ((j == row) and (i == col)):
                if is_tree(forest, j, i): # if a tree is located
                    if bottom_corner_trees_exist_extra_planes(
                        forest=forest,
                        top_left_x=col,
                        top_lefty_y=row,
                        top_right_x=i,
                        top_right_y=j,
                    ):
                        tree_squares_found += 1
    return tree_squares_found


def count_tree_squares(raw_forest: str) -> int:

    # Format forest into array and get dimensions
    forest: list = forest_string_to_2d_array(raw_forest)
    height = width = calculate_side_length(forest)
    # height: int = calculate_height(forest)

    # count the tree squares 
    found_squares = 0

    for j in range(height): # each row
        for i in range(width): # each entry on the row
            if is_tree(forest, j, i): # tree exists
                # new_squares = find_tree_squares(forest, j, i, width)
                new_squares = find_tree_squares_multiple_planes(forest, j, i, width)
                found_squares += new_squares

    return found_squares

def rotate_plane(forest: Forest, step):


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

    # forest = forests_one_square_four_qty[0] 
    # forest = forest_five_and_thirty_squares[1]
    tree_squares = count_tree_squares(forest)
    print(tree_squares)
 