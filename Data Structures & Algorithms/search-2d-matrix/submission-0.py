class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # using binary search, find minimum rows to do the search.
        # once the row identified, do another binary search in that row.
        
        # find which row
        top = 0
        bottom = len(matrix) - 1

        rowLength = len(matrix[0]) - 1

        rowCandidates = -1
        while top <= bottom:
            mid = top + ((bottom - top) // 2)
            midValue = matrix[mid][0]

            # assess if the target on either in this row
            if matrix[mid][0] <= target and target <= matrix[mid][rowCandidates]:
                rowCandidates = mid
                break

            if midValue < target:
                # bottom half
                top = mid + 1
            else:
                # first half
                bottom = mid -1

        if rowCandidates != -1:
            return self.binSearch(matrix[rowCandidates], target)    

        return False

    def binSearch(self, row: List[int], target: int) -> bool:
        l = 0
        r = len(row) - 1

        while l <= r:
            mid = l + ((r-l)//2)
            midValue = row[mid]

            if midValue == target:
                return True

            if midValue < target:
                # go right
                l = mid + 1
            else:
                r = mid - 1

        return False