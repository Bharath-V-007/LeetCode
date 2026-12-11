class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        result = []
        for k in range(len(nums)-2):
            if k > 0 and nums[k] == nums[k-1]:
                continue
            if nums[k] > 0:
                break
            i , j = k+1 , len(nums)-1
            while i < j:
                target = nums[k] + nums[i] + nums[j]
                if target == 0:
                    result.append([nums[k],nums[i],nums[j]])
                    i += 1
                    j -= 1
                    while i < j and nums[i] == nums[i-1]:
                        i += 1
                    while i < j and nums[j] == nums[j+1]:
                        j -= 1
                elif target > 0:
                    j -= 1
                else:
                    i += 1
        return result
