class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        candidate = []
        res = False

        def explore(n, i, j):
            nonlocal res, candidate

            if n == len(word) and ''.join(candidate) == word:
                res = True
                return

            if not res and i < len(board) and j < len(board[0]):
                candidate.append(board[i][j])
                explore(n+1, i+1, j)
                candidate.pop()

            if not res and j < len(board[0]) and i < len(board):
                candidate.append(board[i][j])
                explore(n+1, i, j+1)
                candidate.pop()

        l = len(board[0])
        w = len(board)

        for i in range(l):
            for j in range(w):
                explore(0, i, j)
                if res:
                    return res

        return res