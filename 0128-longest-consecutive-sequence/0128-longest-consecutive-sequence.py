class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        items = set()
        for n in nums:
            items.add(n)
        
        result = 0
        visited = set()
        for n in nums:
            if n - 1 in items or n in visited:
                continue

            visited.add(n)
            i = n
            length = 1
            while i + 1 in items:
                i += 1
                length += 1
            
            result = max(result, length)
        
        return result