class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        row_hash = {}
        col_hash = {}
        block_hash = {}
        row_count = 0
        col_count = 0
        block_count = 0
        ROWS = len(board)
        COLS = len(board[0])
        
        for row in range(ROWS):
            row_hash = {}
            for col in range(COLS):
                if board[row][col] != ".":
                    if board[row][col] not in row_hash:
                        row_count = 1
                        row_hash[board[row][col]] = row_count
                    else:
                        row_hash[board[row][col]] += 1
            
            for value in row_hash.values():
                if value > 1:
                    return False
        
        for col in range(COLS):
            col_hash = {}
            for row in range(ROWS):
                if board[row][col] != ".":
                    if board[row][col] not in col_hash:
                        col_count = 1
                        col_hash[board[row][col]] = col_count
                    else:
                        col_hash[board[row][col]] += 1
            
            for value in col_hash.values():
                if value > 1:
                    return False

        for row in range(0, ROWS, 3):
            for col in range(0, COLS, 3):
                block_hash = {}
                for curr_row in range(row, row + 3):
                    for curr_col in range(col, col + 3):
                        #print(board[curr_row][curr_col])
                        if board[curr_row][curr_col] != ".":
                            if board[curr_row][curr_col] not in block_hash:
                                block_count = 1
                                block_hash[board[curr_row][curr_col]] = block_count
                            else:
                                block_hash[board[curr_row][curr_col]] += 1
                    print("block_hash: ", block_hash)
            
                for value in block_hash.values():
                    if value > 1:
                        return False 

        return True