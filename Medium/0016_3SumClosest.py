class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        result = nums[0] + nums[1] + nums[2]
        min_diff = abs(result - target)
        nums.sort()
        for k in range(len(nums)-2):
            i , j = k+1 , len(nums)-1
            while i < j:
                total = nums[k] + nums[i] + nums[j]
                if total == target:
                    return total
                diff = abs(total - target)
                if diff < min_diff:
                    result = total
                    min_diff = diff
                if total > target:
                    j -= 1
                else:
                    i += 1
        return result
