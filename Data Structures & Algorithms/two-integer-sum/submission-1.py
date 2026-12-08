from collections import defaultdict
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        freq = {}
        for i in range(len(nums)):
            compliment = target - nums[i]
            if compliment in freq:
                print("hi")
                return [freq[compliment],i]
            
            freq[nums[i]] = i
       
        return []
        