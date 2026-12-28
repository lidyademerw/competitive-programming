class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        edge={(a,b) for a,b in edges}
        neighbors={i:[] for i  in range(n)}
        for a,b in edges:
            neighbors[a].append(b)
            neighbors[b].append(a)
        visit=set()
        def dfs(source):
            visit.add(source)
            for neighbor in neighbors[source]:
                if neighbor not in visit:
                    dfs(neighbor)
        dfs(source)  
        return destination in visit

        