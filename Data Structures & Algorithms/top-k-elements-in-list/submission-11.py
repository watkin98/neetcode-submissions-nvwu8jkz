class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}

        for num in nums:
            counts[num] = 1 + counts.get(num, 0)

        new_counts = []

        for count in counts:
            heapq.heappush( new_counts, (counts[count], count))

        heapq.heapify_max(new_counts)
        res = []

        for _ in range(k):
            res.append(heapq.heappop_max(new_counts)[1])

        return res
