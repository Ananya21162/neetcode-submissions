class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # [1,2,3,4,5,6] --> [4,5,6,1,2,3]
        i, j = 0, len(nums)-1
        while i <= j:
            mid = i + (j-i)//2
            if nums[mid] == target:
                return mid
            if nums[i] <= nums[mid]:
                if nums[i] <= target < nums[mid]:
                    j = mid - 1
                else:
                    i = mid + 1
            elif nums[mid] <= nums[j]:
                if nums[mid] < target <= nums[j]:
                    i = mid + 1
                else:
                    j = mid -1
        return -1
