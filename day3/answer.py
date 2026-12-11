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
        # whole_row = 
        # row_as_string = 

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
    # calculate which row to look in 
    side_length = top_right_tree_col - top_left_tree_col
    target_row = row_of_top_trees + side_length
    bottom_left_corner_tree = is_tree(forest, target_row, top_right_tree_col)
    bottom_right_corner_tree = is_tree(forest, target_row, top_left_tree_col)
    if bottom_left_corner_tree and bottom_right_corner_tree:
        return True
    else:
        return False

def find_tree_squares(forest: Forest, row: int, col: int, width: int,) -> int:
    tree_squares_found = 0
    # continue until the end of the row
    for i in range(col + 1, width): # Look for more trees in the remainder of the row
        if is_tree(forest, row, i): # if a tree is located
            if bottom_corner_trees_exist(forest, row, col, i):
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
                new_squares = find_tree_squares(forest, j, i, width)
                found_squares += new_squares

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

    # forest = forests_one_square_four_qty[0] 
    # forest = forest_five_and_thirty_squares[1]
    tree_squares = count_tree_squares(forest)
    print(tree_squares)
 