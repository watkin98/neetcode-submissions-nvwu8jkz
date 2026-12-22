class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        res = False
        seen = set()
        candidate = []

        def explore(x, y):
            nonlocal res
            if len(candidate) == len(word) and ''.join(candidate) == word:
                res = True
                return
            if res or (x, y) in seen or len(candidate) > len(word):
                return
            if x < 0 or y < 0 or x >= len(board) or y >= len(board[0]):
                return
            
            candidate.append(board[x][y])
            if candidate[-1] != word[len(candidate) - 1]:
                candidate.pop()
                return
                
            seen.add((x, y))

            explore(x+1, y)
            explore(x-1, y)
            explore(x, y+1)
            explore(x, y-1)

            candidate.pop()
            seen.remove((x, y))

        for x in range(len(board)):
            for y in range(len(board[0])):
                explore(x, y)
                if res:
                    return True

        return res