class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        adjacents = dict()
        for i in range(len(points)):
            x1, y1 = points[i]
            for j in range(i + 1, len(points)):
                x2, y2 = points[j]
                distance = abs(x1 - x2) + abs(y1 - y2)
                adjacents[(x1, y1)] = adjacents.get((x1, y1), list())
                adjacents[(x2, y2)] = adjacents.get((x2, y2), list())
                adjacents[(x1, y1)].append([distance, [x2, y2]])
                adjacents[(x2, y2)].append([distance, [x1, y1]])
        
        paths = [[0, points[0]]]
        visited = set()
        result = 0

        while len(visited) < len(points):
            d, p = heapq.heappop(paths)
            x, y = p
            if (x, y) in visited:
                continue
            
            visited.add((x, y))
            result += d
            for ad, ap in adjacents.get((x, y), list()):
                if (ap[0], ap[1]) not in visited:
                    heapq.heappush(paths, [ad, ap])
            
        return result

