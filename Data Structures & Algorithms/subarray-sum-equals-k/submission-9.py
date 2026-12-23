class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0

        for i in range(len(nums)):
            for j in range(i, len(nums)):
                y = sum(nums[i:j+1])
                if y == k:
                    res += 1

        return res