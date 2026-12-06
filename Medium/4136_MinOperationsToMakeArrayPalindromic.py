class Solution:
    def minOperations(self, nums: list[int]) -> int:
        parent = {val:val for val in nums}
        size = {val:1 for val in nums}
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        def union(x,y):
            rx = find(x)
            ry = find(y)
            if rx != ry:
                if size[rx] < size[ry]:
                    parent[rx] = ry
                    size[ry] += size[rx]
                else:
                    parent[ry] = rx
                    size[rx] += size[ry]
                return 1
            return 0
        operations = 0
        i , j = 0 , len(nums) - 1
        while i < j:
            if nums[i] != nums[j]:
                operations += union(nums[i],nums[j])
            i += 1
            j -= 1
        return operations
