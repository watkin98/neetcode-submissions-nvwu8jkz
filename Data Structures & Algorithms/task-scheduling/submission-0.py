class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # get a count of the tasks and initialize a time since last completion tracker for each task
        counts = Counter(tasks)
        tasks_left_q = list(counts.items())

        times = {}
        for key in counts:
            times[key] = 0
        # times_q = list(times.items())
        # heapq.heapify(times_q)
        cycles = 0
        seen = []

        heapq.heapify_max(tasks_left_q)
        i = 0
        print(cycles)
        print(times)
        print(tasks_left_q)
        print(seen)
        print()
        while tasks_left_q and i != 10:
            task, task_freq = tasks_left_q[0] 
            if times[task] == 0:
                times = self.initiateACycle(times, tasks_left_q)
                times[task] = n
                cycles += 1
 
                task = list(heapq.heappop(tasks_left_q))
                task[1] -= 1

                heapq.heappush(tasks_left_q, tuple(task))

                while seen:
                    heapq.heappush(tasks_left_q, seen.pop())
            else:
                seen.append(heapq.heappop(tasks_left_q))

                if not tasks_left_q and seen:
                    cycles += 1
                    times = self.initiateACycle(times, tasks_left_q)

                    heapq.heapify_max(seen)
                    tasks_left_q = seen
                    seen = []
            
            i += 1
        
        print(cycles)
        print(times)
        print(tasks_left_q)
        print(seen)
        return cycles

    def initiateACycle(self, times : dict, queue : list) -> dict:
        for time in times:
            times[time] -= 1 if times[time] > 0 else 0
        
        return times




