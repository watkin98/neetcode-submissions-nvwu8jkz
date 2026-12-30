class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []

        for word in strs:
            res.append(str(len(word)) + '#')
            res.append(word)

        return ''.join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):

            if s[i].isdigit() and int(s[i]) > 0:
                length = (int(s[i]))
                i += 2
                word = []

                while length > 0:
                    word.append(s[i])
                    
                    i += 1
                    length -= 1
                    
                res.append(''.join(word))
            
            else:
                i += 2
                res.append('')

        return res