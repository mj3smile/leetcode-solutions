class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        adjacents = dict()
        for i in range(len(points)):
            x1, y1 = points[i]
            adjacents[(x1, y1)] = adjacents.get((x1, y1), list())

            for j in range(i + 1, len(points)):
                x2, y2 = points[j]
                cost = abs(x1 - x2) + abs(y1 - y2)
                adjacents[(x2, y2)] = adjacents.get((x2, y2), list())
                adjacents[(x1, y1)].append([cost, points[j]])
                adjacents[(x2, y2)].append([cost, points[i]])
        
        heap = [[0, points[0]]]
        visited = set()
        result = 0
        while heap and len(visited) < len(points):
            c, p = heapq.heappop(heap)
            x, y = p
            if (x, y) in visited:
                continue

            result += c
            visited.add((x, y))
            for a in adjacents[(x, y)]:
                nx, ny = a[1]
                if (nx, ny) not in visited:
                    heapq.heappush(heap, a)
        
        return result