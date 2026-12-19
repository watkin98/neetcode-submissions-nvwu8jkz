class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        candidate = []
        res = False

        def explore(i, j):
            nonlocal res, candidate
            # print(candidate)
            # print(f"{i}, {j}")
            if len(candidate) == len(word) and ''.join(candidate) == word:
                res = True
                return
            if len(candidate) >= len(word):
                return

            if not res and i < len(board) and j < len(board[0]) and i >= 0 and j >= 0:
                candidate.append(board[i][j])
                explore(i+1, j)
                candidate.pop()

            if not res and i < len(board) and j < len(board[0]) and i > 0 and j > 0:
                #print(1)
                candidate.append(board[i][j])
                explore(i-1, j)
                candidate.pop()

            if not res and j < len(board[0]) and i < len(board) and i >= 0 and j >= 0:
                candidate.append(board[i][j])
                explore(i, j+1)
                candidate.pop()

            if not res and j < len(board[0]) and i < len(board) and i > 0 and j > 0:
                candidate.append(board[i][j])
                explore(i, j-1)
                candidate.pop()

        l = len(board[0])
        w = len(board)

        for i in range(w):
            for j in range(l):
                explore(i, j)
                if res:
                    return res

        return res