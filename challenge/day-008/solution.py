class Solution(object):
    def isValidSudoku(self, board):

        for r in range(9):
            seen = set()
            for c in range(9):
                cell = board[r][c]
                if cell != ".":
                    if cell in seen:
                        return False
                    seen.add(cell)

        for c in range(9):
            seen = set()
            for r in range(9):
                cell = board[r][c]
                if cell != ".":
                    if cell in seen:
                        return False
                    seen.add(cell)


        for box_r in (0, 3, 6):
            for box_c in (0, 3, 6):
                seen = set()
                for r in range(box_r, box_r + 3):
                    for c in range(box_c, box_c + 3):
                        cell = board[r][c]
                        if cell != ".":
                            if cell in seen:
                                return False
                            seen.add(cell)

        return True