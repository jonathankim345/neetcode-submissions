class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_anagram = [0] * 26
        if len(s) != len(t):
            return False
        n = len(s)
        for char in range(n): 
            s_anagram[ord(s[char])-ord('a')] += 1
            s_anagram[ord(t[char])-ord('a')] -= 1
        for char in s_anagram:
            if char != 0: 
                return False
        return True