class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board:
            seenRow=set()
            for num in row:
                if num != "." and num in seenRow:
                        return False
                seenRow.add(num)


        for col in range(9):
            seenCol=set()
            for curr in range(9):
                if board[curr][col]!= "." and board[curr][col] in seenCol:
                        return False
                seenCol.add(board[curr][col])


        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):
                seenBox= set()
                for box_currR in range(box_row, box_row+3):
                    for box_currC in range(box_col, box_col+3):
                        if  board[box_currR][box_currC]!= "." and board[box_currR][box_currC] in seenBox:
                                return False
                        seenBox.add(board[box_currR][box_currC])
        return True
        