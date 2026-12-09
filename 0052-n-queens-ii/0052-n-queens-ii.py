class Solution:
    def totalNQueens(self, n: int) -> int:
        cols = set()
        main_diags = set()  # row - col
        anti_diags = set()  # row + col

        def backtrack(row: int) -> int:
            if row == n:
                return 1

            count = 0
            for col in range(n):
                d1 = row - col
                d2 = row + col

                if col in cols or d1 in main_diags or d2 in anti_diags:
                    continue

                cols.add(col)
                main_diags.add(d1)
                anti_diags.add(d2)

                count += backtrack(row + 1)

                cols.remove(col)
                main_diags.remove(d1)
                anti_diags.remove(d2)

            return count

        return backtrack(0)
        