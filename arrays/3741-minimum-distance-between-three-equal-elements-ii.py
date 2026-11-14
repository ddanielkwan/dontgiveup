# You are given an integer array nums.

# A tuple (i, j, k) of 3 distinct indices is good if nums[i] == nums[j] == nums[k].

# The distance of a good tuple is abs(i - j) + abs(j - k) + abs(k - i), where abs(x) denotes the absolute value of x.

# Return an integer denoting the minimum possible distance of a good tuple. If no good tuples exist, return -1.

 

# Example 1:

# Input: nums = [1,2,1,1,3]

# Output: 6

# Explanation:

# The minimum distance is achieved by the good tuple (0, 2, 3).

# (0, 2, 3) is a good tuple because nums[0] == nums[2] == nums[3] == 1. Its distance is abs(0 - 2) + abs(2 - 3) + abs(3 - 0) = 2 + 1 + 3 = 6.


class Solution:
    def minimumDistance(self, nums: List[int]) -> int:
        pos = defaultdict(list)

        for i, x in enumerate(nums):
            pos[x].append(i)

        ans = float('inf')

        for indices in pos.values():
            if len(indices) < 3: #we are only trying to look at records that have at least 3 
                continue
# |a-b| + |b-c| + |c-a|
# = (b-a) + (c-b) + (c-a)
# = 2(c-a)
            for i in range(len(indices) - 2):
                ans = min(ans, 2 * (indices[i + 2] - indices[i]))

        return ans if ans != float('inf') else -1