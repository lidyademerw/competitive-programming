class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        edge={(a,b) for a,b in connections }
        neighbors={i:[] for i in range(n)}
        for a,b in connections:
            neighbors[a].append(b)
            neighbors[b].append(a)

        visit=set()
        def dfs(city):
            visit.add(city)
            change=0
            for neighbor in neighbors[city]:
                if neighbor not in visit:
                    if(city,neighbor) in edge:
                        change+=1
                    change+=dfs(neighbor)
            return change
        return dfs(0)

