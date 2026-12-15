class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        heapq.heapify(nums)
        self.nums = nums
        self.k = k

    def add(self, val: int) -> int:
        heapq.heappush(self.nums, val)
        print(self.nums)
        temp = []
        for i in range(len(self.nums)):
            temp.append(heapq.heappop(self.nums))

        res = temp[-self.k]
        for num in temp:
            heapq.heappush(self.nums, num)

        print(self.nums)
        print(res)
        print()
        return res