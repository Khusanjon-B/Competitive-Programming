import heapq
class Solution:

    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        
        numCounts = {}
        for i in nums:
            numCounts[i] = numCounts.get(i, 0) + 1
        
        numbers = []

        for key, v in numCounts.items():
            # print(key,v)
            numbers.append([-v, key])
        print(numbers)
        heapq.heapify(numbers)
        print(numbers)
        return [heapq.heappop(numbers)[1] for i in range(k)]
