class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []
        for s in stones:
            heapq.heappush(heap, -s)

        while len(heap) > 1:
            s1 = heapq.heappop(heap) * -1
            s2 = heapq.heappop(heap)

            smash = s1 + s2
            if smash > 0:
                heapq.heappush(heap, -smash)

        if len(heap) == 1:
            return abs(heap[0])
        else:
            return 0