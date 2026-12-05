class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # suffix = [nums[-1]] * len(nums)
        # for i in range(len(nums) - 2, -1, -1):
        #     suffix[i] = nums[i] + suffix[i + 1]

        result = 0
        prefix = list()
        curr_sum = 0

        prefix_sum_count = {0: 1}
        for i in range(len(nums)):
            curr_sum += nums[i]
            result += prefix_sum_count.get(curr_sum - k, 0)
            prefix_sum_count[curr_sum] = prefix_sum_count.get(curr_sum, 0) + 1
            
        return result