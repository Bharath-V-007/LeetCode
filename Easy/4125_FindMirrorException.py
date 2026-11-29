class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        exception = -1
        checklist = set(nums)
        for num in nums:
            number = str(num)[::-1]
            if int(number) not in checklist:
                exception = num
        return exception
