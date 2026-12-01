class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        parem = []

        def explore(opened, closed):
            if opened == closed == n:
                res.append(''.join(parem))
                return

            if opened < n:
                parem.append('(')
                explore(opened + 1, closed)
                parem.pop()

            if closed < opened:
                parem.append(')')
                explore(opened, closed + 1)
                parem.pop()

        explore(0, 0)
        return res