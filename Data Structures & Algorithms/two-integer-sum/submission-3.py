class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        self.target = target
        self.nums = nums
        current_index = 0
        nums_leng = len(nums)
        for i in range(nums_leng):
            for x in range(current_index+1, nums_leng):
                current_number = nums[current_index]
                if current_number + nums[x] == target:
                    return [current_index, x]
            current_index += 1



