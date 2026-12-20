class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        n = len(nums)
        pse , nse = [-1] * n , [n] * n
        stack = []
        for i in range(n):
            while stack and nums[stack[-1]] > nums[i]:
                nse[stack.pop()] = i
            if stack:
                pse[i] = stack[-1]
            stack.append(i)
        base = 1 << (n-1).bit_length()
        tree = [0] * (2 * base)
        tree[base:n+base] = nums
        for p in range(base-1,0,-1):
            tree[p] = max(tree[2*p],tree[2*p+1])
        def find_last(i,t):
            p = base + i
            while p > 1:
                if p % 2 == 1 and tree[p - 1] >= t:
                    p -= 1
                    while p < base:
                        p = 2 * p + 1
                        if tree[p] < t:
                            p -= 1
                    return p - base
                p //= 2
            return -1
        def find_first(i,t):
            p = base + i
            while p > 1:
                if p % 2 == 0 and tree[p + 1] >= t:
                    p += 1
                    while p < base:
                        p *= 2
                        if tree[p] < t:
                            p += 1
                    return p - base
                p //= 2
            return n
        result = 0
        for i,m in enumerate(nums):
            total = (i - pse[i]) * (nse[i] - i)
            result += total
            for t in range(2*m,tree[1]+1,m):
                left = max(pse[i],find_last(i,t))
                right = min(nse[i],find_first(i,t))
                value = (i - left) * (right - i)
                if value == total:
                    break
                result += total - value
        return result
