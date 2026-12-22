class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        row=len(image)
        col=len(image[0])
        start=image[sr][sc]
        def dfs(sr,sc):
            if sr<0 or sr>=row or sc<0 or sc>=col or image[sr][sc]!=start or color==start :
                return
            image[sr][sc]=color  
            dfs(sr-1,sc)
            dfs(sr+1,sc)
            dfs(sr,sc-1)
            dfs(sr,sc+1)
        dfs(sr,sc)
        return image
            


        