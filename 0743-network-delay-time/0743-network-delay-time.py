class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        adjacents = dict()
        for s, d, t in times:
            adjacents[s] = adjacents.get(s, list())
            adjacents[s].append([t, d])
        
        nodes = [[0, k]]
        result = 0

        visited = set()
        while nodes:
            t, d = heapq.heappop(nodes)
            if d in visited:
                continue

            visited.add(d)
            result = max(result, t)
            for nt, nd in adjacents.get(d, list()):
                if nd not in visited:
                    heapq.heappush(nodes, [t + nt, nd])
        
        if len(visited) != n:
            return -1

        return result