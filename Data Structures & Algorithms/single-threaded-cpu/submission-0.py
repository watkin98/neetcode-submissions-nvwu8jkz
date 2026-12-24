class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        time = 0
        tasks_by_enq = [0] * len(tasks)
        res = [-1] * len(tasks)
        finished_counter = 0
        
        for i in range(len(tasks)):
            tasks_by_enq[i] = [tasks[i][0], tasks[i][1], i]
        
        heapq.heapify(tasks_by_enq)

        while tasks_by_enq:
            if time < tasks_by_enq[0][0]:
                time += 1
                continue

            available_tasks = []
            while tasks_by_enq and tasks_by_enq[0][0] <= time:
                available_tasks.append(heapq.heappop(tasks_by_enq))
            
            if len(available_tasks) == 1:
                task = available_tasks[-1]
                time += task[1]
                
                res[task[2]] = finished_counter
                finished_counter += 1
            else:
                tasks_by_time = []
            
                for task in available_tasks:
                    new_task = [task[1], task[0], task[2]]
                    tasks_by_time.append(new_task)

                heapq.heapify(tasks_by_time)
                
                while tasks_by_time:
                    shortest_processing_tasks = [heapq.heappop(tasks_by_time)]
                    while tasks_by_time and shortest_processing_tasks[0][0] == tasks_by_time[0][0]:
                        shortest_processing_tasks.append(heapq.heappop(tasks_by_time))

                    if len(shortest_processing_tasks) == 1:
                        task = shortest_processing_tasks[-1]
                        time += task[0]

                        res[task[2]] = finished_counter
                        finished_counter += 1

        return res