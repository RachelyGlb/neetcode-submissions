class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {}
        heap = []


        for num in nums:
            counter[num]=counter.get(num,0)+1


        for num,count in counter.items():
            if len(heap)<k:
                heapq.heappush(heap,(count,num))
            else:
                if heap[0][0]<count:
                    heapq.heapreplace(heap,(count,num))


        return [num for count, num in heap]
        