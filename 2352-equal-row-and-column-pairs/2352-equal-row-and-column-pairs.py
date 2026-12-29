class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        col=len(grid[0])
        row=len(grid)
        r={i:[] for i in range(row)}
        c={j:[] for j in range(col)}
        for i in range(row):
            for j in range(col):
                r[i].append(grid[i][j])
                c[j].append(grid[i][j])
        res=0
        for i in range(row):
            for j in range(col):
                if r[i]==c[j]:
                    res+=1
        return res