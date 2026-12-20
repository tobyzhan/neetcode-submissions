class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        lo, hi = 0, len(matrix) - 1

        while lo <= hi:
            mid = (lo + hi) // 2

            if target <= matrix[mid][-1] and target >= matrix[mid][0]:
                low, high = 0, len(matrix[mid]) - 1

                while low <= high:
                    middle = (low + high) // 2

                    if target == matrix[mid][middle]:
                        return True
                    elif target < matrix[mid][middle]:
                        high = middle - 1
                    else:
                        low = middle + 1
                return False   
            
            elif target < matrix[mid][0]:
                hi = mid - 1
            
            elif target > matrix[mid][-1]:
                lo = mid + 1
        
        return False