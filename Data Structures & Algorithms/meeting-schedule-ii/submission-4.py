"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        def sort(x):
            return x.start

        intervals.sort(key=sort)
        rooms = 0
        in_use = list()

        for i in intervals:
            while in_use and in_use[0] <= i.start:
                heapq.heappop(in_use)
            
            heapq.heappush(in_use, i.end)
            rooms = max(rooms, len(in_use))
        
        return rooms

