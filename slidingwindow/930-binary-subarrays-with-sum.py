# Given a binary array nums and an integer goal, return the number of non-empty subarrays with a sum goal.

# A subarray is a contiguous part of the array.

 

# Example 1:

# Input: nums = [1,0,1,0,1], goal = 2
# Output: 4
# Explanation: The 4 subarrays are bolded and underlined below:
# [1,0,1,0,1]
# [1,0,1,0,1]
# [1,0,1,0,1]
# [1,0,1,0,1]

# if you jsut do regualr sliding note: we miss  Because the naive sliding window only keeps one left pointer position for each right point 
# [1,0,1]      indices 0..2
# [1,0,1,0]    indices 0..3
# [0,1,0,1]    indices 1..4
# Example 2:


# Input: nums = [0,0,0,0,0], goal = 0
# Output: 15

#Because the naive sliding window only keeps one left pointer position for each right point
class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        
        def helper(goal):
            if goal < 0 : return 0

            l = 0
            res = 0
            curr = 0
            #we are calculating the number of subarrsys which are less <= goal
            #and then caclualting unmber of subarrays which are less than or equal to goal - 1
            #and then subtracting it from first one to get all that goal == goal
            #we shrink window when curr is > goal
            #else we are adding number to res r - l + 1 because
            #if you have array [0] theres. 1 subarray, [0,1] theres +2 so 3 subarrys because theres [0,1] and [1] and [0,1,2] is + 3 becuse [0,1][0,1][1,2]
            for r in range(len(nums)):
                curr += nums[r]

                while curr > goal:
                    curr -= nums[l] 
                    l += 1
                res += (r-l+1)
            return res
        #numbero f subrays <=   goal -1 
        return helper(goal) - helper(goal-1)
        #limitation is beacuse tehre is 0, adding or subtracting 0 doesnt change sum

#Why can't regular sliding window count exact sum?
# Imagine your window currently looks like this:
# [1, 0, 1, 0, 1]
#  L           R


# The sum is 3? No, it's actually 3? Let's count: 1 + 0 + 1 + 0 + 1 = 3.

# We want sum = 2, so we move l forward and remove the first 1.

# Now:
# [1, 0, 1, 0, 1]
#     L        R


# The window is [0, 1, 0, 1].

# Its sum is 2. Great!

# But here's the interesting part.

# We can move l forward one more position:
# [1, 0, 1, 0, 1]
#        L     R


# The window is [1, 0, 1].

# Its sum is ALSO 2!

# Why? Because we removed a zero. Removing zero doesn't change the sum.

# So we have TWO different valid subarrays ending at index 4: