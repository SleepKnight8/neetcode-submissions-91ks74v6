
class Solution:
    def hasDuplicate(self, nums: list[str]) -> bool:
        return len(nums) != len(set(nums))
