class Solution:
    def minSwaps(self, nums: list[int]) -> int:
        wsize = sum(nums)
        left = 0
        right = wsize-1
        minCost = inf
        start = True
        while right < len(nums) + wsize:

            if start:
                start = False
                window = sum(nums[left:right+1])
            else:
                window += nums[right % len(nums)]
                window -= nums[(left-1) % len(nums)]

            minCost = min(wsize - window, minCost)

            right += 1
            left += 1

        return 0 if minCost == inf else minCost