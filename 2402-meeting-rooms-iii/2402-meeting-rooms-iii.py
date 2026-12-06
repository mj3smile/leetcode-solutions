class Solution:
    def mostBooked(self, n: int, meetings: list[list[int]]) -> int:
        # def sort(x):
        #     return x[0]
        
        # meetings.sort(key=sort)
        delayed = list()
        for m in meetings:
            heapq.heappush(delayed, m)

        available = [i for i in range(n)]
        heapq.heapify(available)

        use_count = dict()
        in_use = list()

        # delayed = list()
        while delayed:
            start, end = heapq.heappop(delayed)
            while in_use and in_use[0][0] <= start:
                _, room = heapq.heappop(in_use)
                heapq.heappush(available, room)
            
            if available:
                room = heapq.heappop(available)
                heapq.heappush(in_use, [end, room])
                use_count[room] = use_count.get(room, 0) + 1
            else:
                last_end, room = heapq.heappop(in_use)
                heapq.heappush(in_use, [end + (last_end - start), room])
                use_count[room] = use_count.get(room, 0) + 1
        
        result, count = 0, 0
        for room in range(n):
            room_count = use_count.get(room, 0)
            if room_count > count:
                count = use_count[room]
                result = room
            elif room_count == count and room < result:
                result = room
        
        return result