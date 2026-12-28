class Solution:
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:
        if len(connections)<n-1:
            return -1
        neigbors={i:[] for i in range(n)}
        for a,b in connections:
            neigbors[a].append(b)
            neigbors[b].append(a)

        visit=set()
        res=0
        def dfs(i):
            visit.add(i)
            for neigbor in neigbors[i]:
                if neigbor not in visit:
                    dfs(neigbor)
        for i in range(n):
            if i not in visit:
                res+=1
                dfs(i)
        return res-1


        
        