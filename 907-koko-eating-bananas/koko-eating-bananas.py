class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        
        low = 1
        high = max(piles)
        
        def check(cand):
            return sum([ceil(pile / cand) for pile in piles])
            
        ans = 0
        while low <= high:

            mid = (low + high) // 2
            t = check(mid)
            if check(mid) <= h:      # fast enough
                ans = mid
                high = mid - 1       # try slower
            else:
                low = mid + 1  
        return ans
            