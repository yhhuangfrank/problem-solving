class Solution:
    def topologicalSort(self, n: int, edges: List[List[int]]) -> List[int]:
        adj = {i:[] for i in range(n)}
        for u, v in edges:
            adj[u].append(v)

        topoSort = []
        visit = set()
        path = set()
        for i in range(n):
            if not self.dfs(i, adj, visit, path, topoSort):
                return []
        return topoSort[::-1]
    
    def dfs(self, i, adj, visit, path, topoSort):
        if i in path:
            return False
        if i in visit:
            return True
        path.add(i)
        visit.add(i)
        for neighbor in adj[i]:
            if not self.dfs(neighbor, adj, visit, path, topoSort):
                return False
        topoSort.append(i)
        path.remove(i)
        return True