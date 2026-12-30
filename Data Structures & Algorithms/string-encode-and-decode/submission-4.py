class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []

        for word in strs:
            res.append('wlfbo3247#')
            res.append(word)

        return ''.join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            
            if s[i: i + 10] == 'wlfbo3247#':
                
                i += 10
                word = []

                while i < len(s) and s[i: i + 10] != 'wlfbo3247#':
                    word.append(s[i])
                    i += 1
                    
                res.append(''.join(word))
            
            else:
                i += 1

        return res