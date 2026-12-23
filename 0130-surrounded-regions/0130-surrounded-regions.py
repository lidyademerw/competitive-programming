class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        row=len(board)
        col=len(board[0])
        visit=set()
        def dfs(r,c):
            if r<0 or r>=row or c<0 or c>=col or (r,c) in visit or board[r][c]=="X":
                return None
            visit.add((r,c))
            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c-1)
            dfs(r,c+1)
        for r in range(row):
            dfs(r,0)
            dfs(r,col-1)
        for c in range(col):
            dfs(0,c)
            dfs(row-1,c)
        for r in range(row):
            for c in range(col):
                if board[r][c]=="O" and (r,c) not in visit:
                    board[r][c]="X"