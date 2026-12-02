class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counter = {}
        for task in tasks:
            counter[task] = counter.get(task, 0) + 1
        heap = [-count for count in counter.values()]
        heapq.heapify(heap)

        time = 0
        q = deque()
        while heap or q:
            time += 1
            if heap:
                cnt = 1 + heapq.heappop(heap)
                if cnt:
                    q.append([cnt, time + n])
            else:
                time = q[0][1]
            if q and q[0][1] == time:
                heapq.heappush(heap, q.popleft()[0])
        return time