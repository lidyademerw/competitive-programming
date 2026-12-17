class Solution:
    def containsCycle(self, grid: list[list[str]]) -> bool:
        row=len(grid)
        col=len(grid[0])
        visit=set()
        def dfs(r,c,pr,pc,curval):
            if grid[r][c]!=curval:
                return False
            if (r,c) in visit:
                return True
            visit.add((r,c))
            next=[
                  (r+1,c),
                  (r-1,c),
                  (r,c+1),
                  (r,c-1)]
            for i in next:
                nr,nc=i
                if nc<0 or nc>=col or nr<0 or nr>=row or (nr,nc)==(pr,pc):
                    continue
                if dfs(nr,nc,r,c,curval):
                    return True  
            return False    
        for r in range(row):
            for c in range(col):
                if (r,c) not in visit:
                    if dfs(r,c,-1,-1,grid[r][c]):
                        return True
        return False
        

       

