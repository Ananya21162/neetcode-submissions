class Solution:
    def findMin(self, nums: List[int]) -> int:
        i, j = 0, len(nums)-1
        ans = nums[i]
        while i <= j:
            mid = i + (j-i)//2
            if nums[i] <= nums[mid]:
                ans = min(ans, nums[i])
                i = mid + 1
            elif nums[mid] <= nums[j]:
                ans = min(ans, nums[mid])
                j = mid -1
        return ans

            