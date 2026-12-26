class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        hash_map ={}
        for i in range(len(nums)):
            if nums[i] >1 in hash_map:
                return true 
            else:
                return false
