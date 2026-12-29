class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        col = [row[0] for row in matrix]
        # print(col)
        # BS on col
        i, j = 0 , len(col)-1
        x = 0
        while i <= j:
            mid = i + (j-i)//2
            if target == col[mid]:
                return True
            elif i == mid:
                break
            elif target > col[mid]:
                i = mid
            else:
                j = mid
        if target >= col[i] and target < col[j]:
            x = i
        else:
            x = j
        row = matrix[x]
        i, j = 0 , len(row)-1
        while i <= j:
            mid = i + (j-i)//2
            if target == row[mid]:
                return True
            elif target > row[mid] and target <= row[j]:
                i = mid + 1
            else:
                j = mid - 1
        return False
