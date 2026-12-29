class Solution:
    def ceil(self, val):
        if int(val) == val:
            return val
        else:
            return int(val)+1
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        i, j = 1, max(piles)
        ans = j
        # BS on 1 to n
        while i <= j:
            mid = i + (j-i)//2
            val = 0
            for pile in piles:
                val += self.ceil(pile/mid)
            if val <= h:
                j = mid - 1
                ans = mid
            else:
                i = mid + 1
        return ans