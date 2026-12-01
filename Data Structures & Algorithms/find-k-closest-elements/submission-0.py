class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        
        heap = []

        for num in arr:
            diff = abs(x-num)
            heapq.heappush(heap, (diff, num))

        res = []

        for i in range(k):
            res.append(heapq.heappop(heap)[1])

        return sorted(res)