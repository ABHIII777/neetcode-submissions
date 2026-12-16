class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(len(board)):
            rows = [element for element in board[i] if element != "."]

            if len(rows) != len(set(rows)):
                return False

            columns = [row[i] for row in board if row[i] != "."]

            if len(columns) != len(set(columns)):
                return False

            for rows in range(0, 9, 3):
                for columns in range(0, 9, 3):
                    box = []

                    for r in range(rows, rows + 3):
                        for c in range(columns, columns + 3):
                            if board[r][c] != ".":
                                box.append(board[r][c])

                    if len(box) != len(set(box)):
                        return False
        return True
