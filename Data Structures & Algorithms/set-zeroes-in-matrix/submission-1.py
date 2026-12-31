class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:

        rows = set()
        cols = set()

        for i, row in enumerate(matrix):
            for j, val in enumerate(row):

                if val == 0:
                    rows.add(i)
                    cols.add(j)

        for i, row in enumerate(matrix):
            for j, val in enumerate(row):

                if i in rows or j in cols:
                    matrix[i][j] = 0


        return




        
        