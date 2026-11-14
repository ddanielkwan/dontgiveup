# Given an integer array nums, return the maximum difference 
# between two successive elements in its sorted form. 
# If the array contains less than two elements, return 0.

# You must write an algorithm that runs in linear time and uses linear extra space.

 

# Example 1:

# Input: nums = [3,6,9,1]
# Output: 3
# Explanation: The sorted form of the array is [1,3,6,9], either (3,6) or (6,9) has the maximum difference 3.
# Example 2:

# Input: nums = [10]
# Output: 0
# Explanation: The array contains less than 2 elements, therefore return 0.
 


class Bucket:
    def __init__(self):
        self.used = False
        self.minval = float("inf")
        self.maxval = float("-inf")



# [1, 2, 3, 100]


# We know:
# - Minimum = 1
# - Maximum = 100
# - Number of elements = 4
# - Number of gaps = 3
# The total distance between minimum and maximum is:
# \[
# 100-1=99
# \]

# There are 3 gaps.

# If we distribute 99 equally:
# \[
# 99/3=33
# \]

# This means at least one gap must be 33 or larger.

# Why?

# Because if every gap were smaller than 33, their sum would be smaller than 99.



# Notice something:
# - Bucket 0 contains 1, 2, 3.
# - Bucket 1 is empty.
# - Bucket 2 contains 100.
# The maximum gap inside bucket 0 is only 2.

# But the gap between bucket 0 and bucket 2 is 100 - 3 = 97.

# So we only need to compare the maximum of one bucket with the minimum of the next non-empty bucket.

class Solution:
    def maximumGap(self, nums):
        if len(nums) < 2:
            return 0
        #if you look at 
        #1 2 3 100
        #what is gap? it is at 1 2 3 ---------- 100
        #                             ^
        #we don't care about 2 or 1

        #note if you have n numbers, then you have n-1 gaps
        #1 |2 |3 | 100

        #e.g max - min 100 - 1 = 99
        #this differnce must be distributed across 3 gaps right?
        #gap1 + gap2 + gap3 = 99
        #one gap has max 33 because 99/3 == 33
        #so at least one of the gaps has to be >= 33 because cannot 32 + 32 + 32

        #buclet size is 33
        #0 ------- 32 #what is max gap here? possible only 32

        # any gap inside a bucket < bucketSize

        # actual answer >= bucketSize

        #step 1: calculate buckets
        mini, maxi = min(nums), max(nums)

        bucketSize = max(1, (maxi - mini) // (len(nums) - 1))
        bucketNum = (maxi - mini) // bucketSize + 1
        buckets = [Bucket() for _ in range(bucketNum)]

        #step 2: insert into appropriate buckets 
        for num in nums:
            #we have to minus minimum because
            #100,101,102,103
            ## if bucketSize = 1:
            # 100 // 1 = 100
            # 101 // 1 = 101
            # 102 // 1 = 102
            #
            # we'd need buckets starting at index 100
            idx = (num - mini) // bucketSize #how manybucket widths this number fits into to find bukcet index
            buckets[idx].used = True #this is just optimization
            buckets[idx].minval = min(num, buckets[idx].minval)
            buckets[idx].maxval = max(num, buckets[idx].maxval)

        prevBucketMax = mini
        maxGap = 0
        for bucket in buckets:
            if not bucket.used:
                continue

            maxGap = max(maxGap, bucket.minval - prevBucketMax)
            prevBucketMax = bucket.maxval

        return maxGap