class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_anagram = [0] * 26
        for char in s: 
            s_anagram[ord(char)-ord('a')] += 1
        for char in t: 
            s_anagram[ord(char)-ord('a')] -= 1
        for char in s_anagram:
            if char != 0: 
                return False
        return True