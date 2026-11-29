class Solution:
    def removeInterval(self, intervals: List[List[int]], toBeRemoved: List[int]) -> List[List[int]]:
        result = list()

        ts, te = toBeRemoved
        for s, e in intervals:
            if ts > s and te < e:
                result.append([s, ts])
                result.append([te, e])
            elif ts >= e or te <= s:
                result.append([s, e])
            elif te < e:
                result.append([te, e])
            elif ts > s:
                result.append([s, ts])
        
        return result