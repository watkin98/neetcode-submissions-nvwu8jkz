class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res = ""

        for i in range(len(strs[0])):
            isPrefix = True

            for word in strs:
                if i >= len(word) or word[i] != strs[0][i]:
                    isPrefix = False
                    break

            if isPrefix:
                res += strs[0][i]
            else:
                break

        return res