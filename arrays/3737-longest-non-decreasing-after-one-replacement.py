# You are given an integer array nums.

# You are allowed to replace at most one element in the array with any other integer value of your choice.

# Return the length of the longest non-decreasing subarray that can be obtained after performing at most one replacement.

# An array is said to be non-decreasing if each element is greater than or equal to its previous one (if it exists).

 

# Example 1:

# Input: nums = [1,2,3,1,2]

# Output: 4

# Explanation:

# Replacing nums[3] = 1 with 3 gives the array [1, 2, 3, 3, 2].

# The longest non-decreasing subarray is [1, 2, 3, 3], which has a length of 4.

# Example 2:

# Input: nums = [2,2,2,2,2]

# Output: 5

# Explanation:

# All elements in nums are equal, so it is already non-decreasing and the entire nums forms a subarray of length 5.


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        #prefix sum
        n = len(nums)

        L = [1] * n #everyone longest is itself
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                L[i] = L[i - 1] + 1

        #after this L should have values of highest nondcecraesing subaray ending at i

        R = [1] * n #longest decreasing starting at i
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                R[i] = R[i + 1] + 1

        ans = max(L)  # no replacement

        for i in range(n):
            left = L[i - 1] if i > 0 else 0
            right = R[i + 1] if i + 1 < n else 0

            # this is wht we would do if we were to choose one side
            #and if we were eto change THIS current element
            ans = max(ans, left + 1)
            ans = max(ans, right + 1)

            # replace and connect both sides only eleigible if left number is less than right
            #goood case
            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left + 1 + right)

        return ans