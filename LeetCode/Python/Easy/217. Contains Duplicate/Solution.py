class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        # hash_map ={}
        # for i in nums:
        #     if i  in hash_map:
        #         return True 
        #     hash_map[i] =1
        # return False
        return len(nums) != len(set(nums))