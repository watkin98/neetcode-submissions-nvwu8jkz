class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for i, p in enumerate(points):
            x, y = p[0], p[1]
            d = math.sqrt(x*x + y*y)
            heapq.heappush(heap, (d, i))

        res = []
        for _ in range(0, k):
            idx = heapq.heappop(heap)
            res.append(points[idx[1]])

        return res