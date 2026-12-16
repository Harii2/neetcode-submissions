from collections import deque, Counter
import heapq
class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        counter = Counter(tasks)
        max_heap = [
            -val for val in counter.values()
        ]
        heapq.heapify(max_heap)
        queue = deque()

        time = 0
        while max_heap or queue:
            time += 1
            if max_heap:
                count = heapq.heappop(
                    max_heap
                )
                count += 1 
                if count < 0:
                    available_time = time + n 
                    queue.append(
                        (count, available_time)
                    )
            
            if queue and queue[0][1] == time:
                count, _ = queue.popleft()
                heapq.heappush(
                    max_heap, count
                )
        
        return time

        