class Solution:
    def nearestExit(self, maze: list[list[str]], entrance: list[int]) -> int:
        row=len(maze)
        col=len(maze[0])
        start=tuple(entrance)
        q=deque([start])
        res=0
        visit=set([start])
        while q:
            for n in range(len(q)):
                r,c=q.popleft()
                if [r,c]!=entrance and (r==0 or c==0 or r==row-1 or c==col-1):
                    return res
                for i,j in [[r+1,c],[r-1,c],[r,c-1],[r,c+1]]:
                    if 0<=i<row and 0<=j<col and  maze[i][j]=="." and (i,j) not in visit:
                        q.append((i,j))
                        visit.add((i,j))

            res+=1
        return -1