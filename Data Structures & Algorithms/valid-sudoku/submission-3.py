class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            seen_rows = set()
            for j in range(9):
                if board[i][j] == ".":
                    continue
                if board[i][j] not in seen_rows:
                    seen_rows.add(board[i][j])
                else:
                    return False

        for j in range(9):
            seen_cols = set()
            for i in range(9):
                if board[i][j] == ".":
                    continue
                if board[i][j] not in seen_cols:
                    seen_cols.add(board[i][j])
                else:
                    return False

        for box in range(9):
            seen = set()
            for i in range(3):
                for j in range(3):
                    row = (box //3) * 3 + i
                    col = (box % 3) * 3 + j
                    if board[row][col] == ".":
                        continue
                    if board[row][col] in seen:
                        return False
                    seen.add(board[row][col])

        return True