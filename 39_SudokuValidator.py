def is_valid_sudoku(board):
    # check rows
    for row in board:
        nums = [x for x in row if x != '.']
        if len(nums) != len(set(nums)):
            return False

    # check columns
    for col in zip(*board):
        nums = [x for x in col if x != '.']
        if len(nums) != len(set(nums)):
            return False

    # check 3x3 subgrids
    for i in range(0, 9, 3):
        for j in range(0, 9, 3):
            block = []
            for x in range(3):
                for y in range(3):
                    val = board[i+x][j+y]
                    if val != '.':
                        block.append(val)
            if len(block) != len(set(block)):
                return False
    return True

# Example Board
board = [
    ["5","3",".",".","7",".",".",".","."],
    ["6",".",".","1","9","5",".",".","."],
    [".","9","8",".",".",".",".","6","."],
    ["8",".",".",".","6",".",".",".","3"],
    ["4",".",".","8",".","3",".",".","1"],
    ["7",".",".",".","2",".",".",".","6"],
    [".","6",".",".",".",".","2","8","."],
    [".",".",".","4","1","9",".",".","5"],
    [".",".",".",".","8",".",".","7","9"]
]

print("Valid Sudoku" if is_valid_sudoku(board) else "Invalid Sudoku")
