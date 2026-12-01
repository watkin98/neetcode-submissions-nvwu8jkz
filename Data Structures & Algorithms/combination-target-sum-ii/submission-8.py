class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()

        def explore(i, comb, curSum):
            if curSum == target:
                res.append(comb.copy())
                return
            if curSum > target or i >= len(candidates):
                return

            comb.append(candidates[i])
            explore(i+1, comb, curSum + candidates[i])

            comb.pop()
            i += 1
            
            while i < len(candidates) and candidates[i] == candidates[i-1]:
                i += 1
            explore(i, comb, curSum)

        explore(0, [], 0)
        return res
