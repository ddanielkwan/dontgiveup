# Given a list of non-negative integers nums, arrange them such that they form the largest number 
# and return it.

# Since the result may be very large, so you need to return a string instead of an integer.

 

# Example 1:

# Input: nums = [10,2]
# Output: "210"
# Example 2:

# Input: nums = [3,30,34,5,9]
# Output: "9534330"


class Solution:
    def largestNumber(self, nums: List[int]) -> str:
         # convert everything to strings because we're comparing
        # concatenations like "330" vs "303", not numeric values.
        for i, num in enumerate(nums):
            nums[i] = str(num)

        def compare(n1, n2): 
             # Ask:
            # Which creates a larger number?
            #
            # Option 1: n1 before n2
            #   n1+n2
            #
            # Option 2: n2 before n1
            #   n2+n1
            #
            # Example:
            # n1 = "3", n2 = "30"
            #
            # "330" vs "303"
            #
            # Since "330" is larger, we want "3" first.
            if n1 + n2 > n2 + n1: 
                return -1 #put n1 before n2
            else:
                return 1
        nums = sorted(nums, key=cmp_to_key(compare))
        return str(int("".join(nums)))

