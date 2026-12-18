class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # loop each row
        for i in range(len(board)):
            result = self.isValidNum(board[i])

            if result is False:
                return False

        # loop each columns
        for i in range(len(board)):
            # construct columns
            columns: List[str] = []
            for j in range(len(board)):
                columns.append(board[j][i])
            
            result = self.isValidNum(columns)

            if result is False:
                return False
        
        square = self.getSquare(board, 0, 0)
        if self.isValidNum(square) is False:
            return False
        square = self.getSquare(board, 0, 3)
        if self.isValidNum(square) is False:
            return False
        square = self.getSquare(board, 0, 6)
        if self.isValidNum(square) is False:
            return False

        square = self.getSquare(board, 3, 0)
        if self.isValidNum(square) is False:
            return False
        square = self.getSquare(board, 3, 3)
        if self.isValidNum(square) is False:
            return False
        square = self.getSquare(board, 3, 6)
        if self.isValidNum(square) is False:
            return False
        
        square = self.getSquare(board, 6, 0)
        if self.isValidNum(square) is False:
            return False
        square = self.getSquare(board, 6, 3)
        if self.isValidNum(square) is False:
            return False
        square = self.getSquare(board, 6, 6)
        if self.isValidNum(square) is False:
            return False

        return True

    def getSquare(self, board: List[List[str]], row: int, col: int) -> List[str]:
        square: List[str] = []

        square.append(board[row][col])
        square.append(board[row][col+1])
        square.append(board[row][col+2])
        
        square.append(board[row+1][col])
        square.append(board[row+1][col+1])
        square.append(board[row+1][col+2])
        
        square.append(board[row+2][col])
        square.append(board[row+2][col+1])
        square.append(board[row+2][col+2])

        return square

    def isValidNum(self, nums: List[str]) -> bool:
        check = set()
        
        for i in range(len(nums)):
            if nums[i] == '.':
                continue
            else:
                number = int(nums[i])

                if number in check:
                    return False
                else:
                    check.add(number)
        
        return True