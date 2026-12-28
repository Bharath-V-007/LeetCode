class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        def euc(a,b):
            while b:
                a , b = b , a % b
            return a
        states = {}
        count = 0
        for num in nums:
            new_state = {}
            new_state[(num,num)] = 1
            if states:
                for key,val in states.items():
                    pair = (euc(key[0] , num) , key[1] & num)
                    if pair not in new_state:
                        new_state[pair] = val
                    else:
                        new_state[pair] += val
            states = new_state
            for key,val in states.items():
                if key[0] == key[1]:
                    count += val
        return count
