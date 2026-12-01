
class Solution(object):
    def getMaximumGold(self, grid):

        ans = [0]
        n = len(grid)
        m = len(grid[0])

        def dfs(row, col, tot):
            if row < 0 or row >= n or col < 0 or col >= m or grid[row][col] == 0:
                return

            temp = grid[row][col]
            tot += temp

            ans[0] = max(ans[0], tot)

            grid[row][col] = 0

            dfs(row + 1, col, tot)
            dfs(row - 1, col, tot)
            dfs(row, col + 1, tot)
            dfs(row, col - 1, tot)

            grid[row][col] = temp

        for i in range(n):
            for j in range(m):
                dfs(i, j, 0)

        return ans[0]
