class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        visit=set()
        res=0
        def dfs(n):
            visit.add(n)
            for neighbor in range(len(isConnected)):
                if isConnected[n][neighbor]==1 and neighbor not in visit:
                    dfs(neighbor)
        for i in range(len(isConnected)):
            if i not in visit:
                res+=1
                dfs(i)
        return res

