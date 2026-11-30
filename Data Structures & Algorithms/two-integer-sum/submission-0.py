class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i, num in enumerate(nums):
            difference = target - num
            if difference not in hashmap:
                hashmap[num] = i
            else:
                return [hashmap[difference], i]
        return []


