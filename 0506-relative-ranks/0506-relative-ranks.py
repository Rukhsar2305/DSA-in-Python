class Solution(object):
    def findRelativeRanks(self, score):
        sorted_scores = sorted(score, reverse=True)

        rank = {
            value: i + 1
            for i, value in enumerate(sorted_scores)
        }

        result = []

        for num in score:
            r = rank[num]

            if r == 1:
                result.append("Gold Medal")
            elif r == 2:
                result.append("Silver Medal")
            elif r == 3:
                result.append("Bronze Medal")
            else:
                result.append(str(r))
        
        return result