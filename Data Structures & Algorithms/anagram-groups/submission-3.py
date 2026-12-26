from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # How do we want to group the anagrams?
        # We want to have some kind of dictionary I guess
        anagrams = defaultdict(list)
        for s in strs:
            anagram = [0] * 26
            for char in s: 
                anagram[ord(char)-ord('a')] += 1
            anagram = tuple(anagram)
            anagrams[anagram].append(s)
        return list(anagrams.values())