class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if len(stones) == 1:
            return stones[0]

        max_heap = [-x for x in stones]

        heapq.heapify(max_heap)

        while len(max_heap) > 1:
            x, y = heapq.heappop(max_heap), heapq.heappop(max_heap)

            if y > x:
                heapq.heappush(max_heap, x - y)
        
        return -max_heap[0] if max_heap else 0