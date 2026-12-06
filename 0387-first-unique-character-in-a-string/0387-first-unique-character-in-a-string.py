class Solution(object):
    def firstUniqChar(self, s):
        
        freq = {}

        # Count frequency of each character
        for char in s:
            freq[char] = freq.get(char, 0) + 1

        # Find first character with frequency 1
        for i in range(len(s)):
            if freq[s[i]] == 1:
                return i
        
        return -1