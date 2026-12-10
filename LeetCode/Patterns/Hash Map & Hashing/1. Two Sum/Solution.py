class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        visited = {}

        for i, num in enumerate(nums):
            required = target - num

            if required in visited:
                return [visited[required], i]

            visited[num] = i