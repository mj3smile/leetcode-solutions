class Solution:
    def jump(self, nums: List[int]) -> int:
        def dfs(i, cache):
            if i >= len(nums) - 1:
                return 0
            if i in cache:
                return cache[i]
            
            result = len(nums)
            for j in range(1, nums[i] + 1):
                result = min(result, dfs(i + j, cache))
            
            cache[i] = result + 1
            return cache[i]
        
        return dfs(0, dict())