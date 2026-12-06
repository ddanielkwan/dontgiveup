
# You are given an integer n indicating there are n specialty retail stores. 
# There are m product types of varying amounts, which are given as a 0-indexed 
# integer array quantities, where quantities[i] represents the number of products of the ith product type.

# You need to distribute all products to the retail stores following these rules:

# A store can only be given at most one product type but can be given any amount of it.
# After distribution, each store will have been given some number of products (possibly 0). 
# Let x represent the maximum number of products given to any store. 
# You want x to be as small as possible, i.e., you want to minimize the maximum number of products that are given to any store.
# Return the minimum possible x.

 

# Example 1:

# Input: n = 6, quantities = [11,6]
# Output: 3
# Explanation: One optimal way is:
# - The 11 products of type 0 are distributed to the first four stores in these amounts: 2, 3, 3, 3
# - The 6 products of type 1 are distributed to the other two stores in these amounts: 3, 3
# The maximum number of products given to any store is max(2, 3, 3, 3, 3, 3) = 3.



# Binary search the minimum maximum products per store; 
# for a given limit m, calculate how many stores each product type needs using ceil(q / m).
class Solution:

    # f every store can hold at most m products, how many stores would I need to distribute everything?
    def minimizedMaximum(self, n: int, quantities: List[int]) -> int:
        
        def canDistribute(m):

            storesNeeded = 0

            for q in quantities:
                #11 / m = 3
                #3 3 3 2 = 4 stores
                storesNeeded += math.ceil(q / m)

            return storesNeeded <= n

        l = 1
        r = max(quantities)
        res = float("inf")
        while l <= r:

            m = l + (r - l) // 2

            if canDistribute(m):
                res = m
                r = m - 1
            else:
                l = m + 1

        return res