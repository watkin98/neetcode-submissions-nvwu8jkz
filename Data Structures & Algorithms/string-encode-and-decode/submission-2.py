class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []

        for word in strs:
            res.append(str(len(word)) + '^%$')
            res.append(word)
            res.append('#')

        return ''.join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        delims = set(['^', '%', '$'])
        i = 0
        print(s)
        while i < len(s):

            if s[i].isdigit() and int(s[i]) > 0:
                i += 4
                word = ['']

                while s[i] not in delims:
                    word.append(s[i])
                    i += 1

                    if s[i] == '#':
                        break

                res.append(''.join(word))
            
            else:
                i += 4
                res.append('')

            i += 1

        return res