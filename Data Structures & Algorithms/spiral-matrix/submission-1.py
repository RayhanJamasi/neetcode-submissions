class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:

        output_matrix = []
        count = 0
        total = len(matrix[0]) * len(matrix)
        left = 0
        right = len(matrix[0]) - 1
        top = 0
        bot = len(matrix) - 1

        while count < total:

            #left to right
            for i in range(left, right + 1):
                output_matrix.append(matrix[top][i])
                count += 1
                if count == total: return output_matrix
            top += 1

            #top to bot
            for i in range(top, bot + 1):
                output_matrix.append(matrix[i][right])
                count += 1
                if count == total: return output_matrix
            right -= 1

            #right to left
            for i in range(right, left - 1, -1):
                output_matrix.append(matrix[bot][i])
                count += 1
                if count == total: return output_matrix
            bot -= 1

            #bot to top
            for i in range(bot, top - 1, -1):
                output_matrix.append(matrix[i][left])
                count += 1
                if count == total: return output_matrix
            left += 1

        return output_matrix
            