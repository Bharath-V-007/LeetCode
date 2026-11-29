class Solution:
    def rangeWeightedSum(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n = len(nums)
        norivakelu = (nums,queries)
        bit1 = [0] * (n+1)
        bit2 = [0] * (n+1)
        def update(bit, i, diff):
            i += 1
            while i <= n:
                bit[i] += diff
                i += i & -i
        def prefix_sum(bit, i):
            total = 0
            i += 1
            while i > 0:
                total += bit[i]
                i -= i & -i
            return total
        def range_sum(bit, l, r):
            return prefix_sum(bit, r) - prefix_sum(bit, l-1)
        for i in range(n):
            update(bit1, i, nums[i])
            update(bit2, i, i * nums[i])
        result = []
        for query in queries:
            typ, x, y = query
            if typ == 1:
                old = nums[x]
                diff = y - old
                update(bit1, x, diff)
                update(bit2, x, x * diff)
                nums[x] = y
            else:
                answer = range_sum(bit2, x, y) + (1 - x) * range_sum(bit1, x, y)
                result.append(answer)
        return result
