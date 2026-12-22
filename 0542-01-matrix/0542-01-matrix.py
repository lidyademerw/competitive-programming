class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        row=len(mat)
        col=len(mat[0])
        q=deque()
        dis=[[float("inf") for i in range(col)] for i in range(row)]
        if not mat:
            return mat
        for i in range(row):
            for j in range(col):
                if mat[i][j]==0:
                    dis[i][j]=0
                    q.append((i,j))
        while q:
            i,j=q.popleft()
            for r,c in [[i+1,j],[i-1,j],[i,j-1],[i,j+1]]:
                if 0<=r<row and 0<=c<col:
                    if dis[r][c]>dis[i][j] + 1:
                        dis[r][c]=dis[i][j]+1
                        q.append((r,c))
        return dis




        