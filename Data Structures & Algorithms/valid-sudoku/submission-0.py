from math import isqrt

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        side_length = len(board)
        size = isqrt(side_length)

        rows = [set() for _ in range(side_length)]
        cols = [set() for _ in range(side_length)]
        boxes = [set() for _ in range(side_length)]

        for r, row in enumerate(board):
            for c, value in enumerate(row):
                if value == '.':
                    continue

                if value in rows[r]:
                    return False
                else:
                    rows[r].add(value)
                if value in cols[c]:
                    return False
                else:
                    cols[c].add(value)

                box_number = (r // size) * size + (c // size)

                if value in boxes[box_number]:
                    return False
                else:
                    boxes[box_number].add(value)

        return True