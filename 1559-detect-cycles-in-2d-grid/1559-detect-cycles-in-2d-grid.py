class Solution:
    def containsCycle(self, grid: list[list[str]]) -> bool:
        row=len(grid)
        col=len(grid[0])
        visit=[[False]*col for _ in range(row)]
        direction=((-1,0),(1,0),(0,-1),(0,1))
        def dfs(r,c,pr,pc,curval):
            if grid[r][c]!=curval:
                return False
            if  visit[r][c]:
                return True
            visit[r][c] = True
            for dr,dc in direction:
                nr=r+dr
                nc=c+dc
                if nc<0 or nc>=col or nr<0 or nr>=row or (nr,nc)==(pr,pc):
                    continue
                if dfs(nr,nc,r,c,curval):
                    return True  
            return False    
        for r in range(row):
            for c in range(col):
                if not visit[r][c]:
                    if dfs(r,c,-1,-1,grid[r][c]):
                        return True
        return False
        

       

