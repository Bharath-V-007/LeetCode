class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        arr1 , arr2 = {} , {}
        for i,ch in enumerate(s):
            if ch not in arr1:
                arr1[ch] = [i]
            else:
                arr1[ch].append(i)
        for i,ch in enumerate(t):
            if ch not in arr2:
                arr2[ch] = [i]
            else:
                arr2[ch].append(i)
        result = 0
        for key in arr1.keys():
            for i in range(len(arr1[key])):
                result += abs(arr1[key][i] - arr2[key][i])
        return result
