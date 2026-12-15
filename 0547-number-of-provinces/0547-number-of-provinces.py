class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        self.res=0
        visit=len(isConnected)*[0]
        def dfs(node):
            visit[node]=1
            for i in range(len(isConnected)):
                if isConnected[node][i]==1 and visit[i]==0:
                    dfs(i)
        for i in range(len(isConnected)):
            if visit[i]==0:
                self.res+=1
                dfs(i)
        return self.res