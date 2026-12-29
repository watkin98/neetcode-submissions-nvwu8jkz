class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        count = { 0 : 0, 1 : 0, 2 : 0}

        for num in nums:
            count[num] += 1

        key = 0
        for i in range(len(nums)):
            if count[key] == 0:
                while count[key] == 0:
                    key += 1

            nums[i] = key
            count[key] -= 1