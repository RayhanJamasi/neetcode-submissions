class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        output_matrix = []
        count = 0
        max_count = len(matrix) * len(matrix[0])
        top = 0
        bottom = len(matrix) - 1
        left = 0
        right = len(matrix[0]) - 1

        while count < max_count:

            for j in range(left, right + 1):
                count += 1
                output_matrix.append(matrix[top][j])
            top += 1

            if count == max_count: break
            for i in range(top, bottom + 1):
                count += 1
                output_matrix.append(matrix[i][right])
            right -= 1

            if count == max_count: break
            for j in range(right, left - 1, -1):
                count += 1
                output_matrix.append(matrix[bottom][j])
            bottom -= 1

            if count == max_count: break
            for i in range(bottom, top - 1, -1):
                count += 1
                output_matrix.append(matrix[i][left])
            left += 1

        return output_matrix