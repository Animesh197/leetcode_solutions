class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        for i in range(len(nums)):
            nums[i] = abs(nums[i])

        nums.sort()
        ans = nums[-1]*nums[-2]*10**5
        return ans
            
        