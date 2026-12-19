class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        res = False
        visited = set()

        def explore(i, j, k):
            nonlocal res
            if k == len(word):
                res = True
                return
            if res:
                return
            if i < 0 or i >= len(board) or j < 0 or j >= len(board[0]):
                return
            if (i, j) in visited or board[i][j] != word[k]:
                return

            visited.add((i, j))
            explore(i + 1, j, k + 1)
            explore(i - 1, j, k + 1)
            explore(i, j + 1, k + 1)
            explore(i, j - 1, k + 1)
            visited.remove((i, j))

        l = len(board[0])
        w = len(board)

        for i in range(w):
            for j in range(l):
                explore(i, j, 0)
                if res:
                    return res

        return res