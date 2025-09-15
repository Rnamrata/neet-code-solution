from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for i in range(len(strs)):
            sorted_word = ''.join(sorted(strs[i]))
            if sorted_word not in groups:
                groups[sorted_word] = []

            groups[sorted_word].append(strs[i])

        return list(groups.values())