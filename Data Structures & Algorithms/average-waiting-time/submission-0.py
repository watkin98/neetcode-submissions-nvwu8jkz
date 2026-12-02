class Solution:
    def averageWaitingTime(self, customers: List[List[int]]) -> float:
        res = 0.0
        clock = 0
        n = len(customers)

        for i in range(len(customers)):

            arrival = customers[i][0]
            time = customers[i][1]
            wait = 0
            start = clock
            if arrival > clock:
                clock = arrival
                start = clock

            end = clock + time
            wait = end - arrival
            res += wait
            clock = end

        return res / n
