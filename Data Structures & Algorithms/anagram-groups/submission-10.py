class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = []
        counts = {}

        for word in strs:
            char_count = [0] * 26

            for i in range(len(word)):
                char = ord(word[i]) - ord('a')
                char_count[char] += 1

            key = tuple(char_count)

            if key in counts:
                counts[key].append(word)
            else:
                counts[key] = [word]

        return list(counts.values())

