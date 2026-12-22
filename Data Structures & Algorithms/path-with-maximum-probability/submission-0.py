class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        adj = {i: [] for i in range(n)}
        for (n1, n2), p in zip(edges, succProb):
            adj[n1].append((p, n2))
            adj[n2].append((p, n1))
        visit = set()
        max_heap = [(-1, start_node)]
        while max_heap:
            p1, node = heapq.heappop(max_heap)
            if node == end_node:
                return abs(p1)
            visit.add(node)
            for p2, neighbor in adj[node]:
                if neighbor not in visit:
                    p3 = -1 * abs(p1) * abs(p2)
                    heapq.heappush(max_heap, (p3, neighbor))
        return 0