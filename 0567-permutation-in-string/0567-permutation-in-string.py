class Solution(object):
    def checkInclusion(self, s1, s2):
        if len(s1) > len(s2):
            return False

        count1 = [0] * 26
        count2 = [0] * 26

        for ch in s1:
            count1[ord(ch) - ord('a')] += 1

        window = len(s1)

        for i in range(window):
            count2[ord(s2[i]) - ord('a')] += 1

        if count1 == count2:
            return True

        for right in range(window, len(s2)):

            new_char = s2[right]
            old_char = s2[right - window]

            count2[ord(new_char) - ord('a')] += 1
            count2[ord(old_char) - ord('a')] -= 1

            if count1 == count2:
                return True

        return False