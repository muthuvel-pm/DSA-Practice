class Solution(object):
    def numIslands(self, grid):
       
        ans = [0]
        total = [0]
        n = len(grid)
        m = len(grid[0])

        def dfs(row,col):
            if row < 0 or row >= n or col < 0 or col >= m or grid[row][col] == "0":
                return
            
            total[0] += 1
            
            grid[row][col] = "0"

            dfs(row+1,col)
            dfs(row-1,col)
            dfs(row,col+1)
            dfs(row,col-1)

            
            if total[0]>0 and row==i and col==j:
                ans[0] += 1 
                total[0] = 0


        for i in range(n):
            for j in range(m):
                dfs(i,j)
        
        return ans[0]

        """
        :type grid: List[List[str]]
        :rtype: int
        """
        
