class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        candidate = []
        res = []

        def explore(openN, closedN):
            if openN == closedN == n:
                res.append(''.join(candidate))
                return
            
            if openN < n:
                candidate.append('(')
                explore(openN + 1, closedN)
                candidate.pop()
            if closedN < openN:
                candidate.append(')')
                explore(openN, closedN + 1)
                candidate.pop()

        explore(0, 0)
        return res