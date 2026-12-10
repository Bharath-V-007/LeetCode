class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        elements = {value:index for index,value in enumerate(nums)}
        for num,new in operations:
            index = elements[num]
            nums[index] = new
            elements[new] = elements.pop(num)
        return nums
