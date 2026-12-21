class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        res = False
        seen = set()
        candidate = []

        def explore(x, y):
            nonlocal res
            if res or (x, y) in seen or len(candidate) > len(word):
                return
            if x < 0 or y < 0 or x >= len(board) or y >= len(board[0]):
                return
            if ''.join(candidate) == word:
                res = True
                return
            
            candidate.append(board[x][y])
            seen.add((x, y))

            explore(x+1, y)
            explore(x-1, y)
            explore(x, y+1)
            explore(x, y-1)

            candidate.pop()
            seen.remove((x, y))

        for x in range(len(board)):
            for y in range(len(board[0])):
                if res:
                    return True
                explore(x, y)

        return False