class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        row=len(grid)
        col=len(grid[0])
        q=deque()
        fresh=0
        for i in range(row):
            for j in range(col):
                if grid[i][j]==2:
                    q.append((i,j))
                elif grid[i][j]==1:
                    fresh+=1
        if fresh==0:
            return 0
        time=-1
        while q:
            s=len(q)
            time+=1 
            for m in range(s):
                i,j=q.popleft()
                for r,c in [[i+1,j],[i-1,j],[i,j-1],[i,j+1]]:
                    if 0<=r<row and 0<=c<col and grid[r][c]==1:
                        grid[r][c]=2
                        fresh-=1
                        q.append((r,c)) 
        return time if fresh==0 else -1
        