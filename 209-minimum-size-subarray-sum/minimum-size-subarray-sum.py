class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        right = 0
        window = 0
        size = -1
        while right < len(nums):
            
            window += nums[right]

            if window >= target:
                if size == -1:
                    size = right - left + 1
                else:
                    size = min(right - left + 1, size)

            while window >= target:
                window -= nums[left]
                left += 1
                if window >= target:
                    if size == -1:
                        size = right - left + 1
                    else:
                        size = min(right - left + 1, size)
        
            right += 1
            
        return 0 if size == -1 else size
