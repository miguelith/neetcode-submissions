class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for s in strs:
            anagram = str(sorted(s))
            if anagram not in groups:
                groups[anagram] = [s]
            else:
                groups[anagram].append(s)
        return [ value for value in groups.values() ]