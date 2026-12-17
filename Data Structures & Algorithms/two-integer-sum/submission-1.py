class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map = {}
        for key, val in enumerate(nums):
            hash_map[val] = key

        for key, val in enumerate(nums):
            if target - val in hash_map and hash_map[target-val] != key:
                return [key, hash_map[target-val]]
        return []

        