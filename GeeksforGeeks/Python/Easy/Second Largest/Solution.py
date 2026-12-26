class Solution:
    def getSecondLargest(self, arr: list[int]) -> int:
        # code here
        largest = float("-inf")
        s_largest = float("-inf")
        for i in range (0,len(arr)):
          if  arr[i]>largest:
              s_largest = largest 
              largest= arr[i]
          elif arr[i]>s_largest and arr[i] != largest:
              s_largest = arr[i]
        if s_largest == float("-inf"):

                    return -1
        return s_largest
           