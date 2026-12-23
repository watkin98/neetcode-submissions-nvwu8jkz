class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0

        for i in range(len(nums)):
            for j in range(i, len(nums)+1):
                y = sum(nums[i:j])
                if y == k:
                    res += 1

        return res