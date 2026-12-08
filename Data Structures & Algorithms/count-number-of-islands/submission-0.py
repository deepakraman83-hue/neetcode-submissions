class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return
        counter=0
        row,col=len(grid),len(grid[0])
        def dfs(r,c):
            if r<0 or c<0 or r>=row or c>=col or grid[r][c]=='0':
                return
            grid[r][c]='0'
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r,c-1)
            dfs(r+1,c)
        
        for r in range(row):
            for c in range(col):
                if grid[r][c]=='1':
                    counter+=1
                    dfs(r,c)
        return counter
#time and space complexity are O(M × N), where M is the number of rows and N is the number of columns.
