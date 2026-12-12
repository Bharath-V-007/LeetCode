class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        num1 , num2 = 0 , 0
        for num in nums:
            val = abs(num)
            if val > num1:
                num1 , num2 = val , num1
            elif val > num2:
                num2 = val
        result = num1 * num2 * 10 ** 5
        return result
