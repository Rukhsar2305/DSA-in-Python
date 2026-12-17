class Solution(object):
    def thirdMax(self, nums):
        unique_nums = list(set(nums))
        unique_nums.sort(reverse=True)

        if len(unique_nums) >= 3:
            return unique_nums[2]
        
        return unique_nums[0]