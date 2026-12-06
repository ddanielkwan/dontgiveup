# You are given two integer arrays nums1 and nums2 sorted in non-decreasing order and an integer k.

# Define a pair (u, v) which consists of one element from the first array and one element from the second array.

# Return the k pairs (u1, v1), (u2, v2), ..., (uk, vk) with the smallest sums.

 

# Example 1:

# Input: nums1 = [1,7,11], nums2 = [2,4,6], k = 3
# Output: [[1,2],[1,4],[1,6]]
# Explanation: The first 3 pairs are returned from the sequence: [1,2],[1,4],[1,6],[7,2],[7,4],[11,2],[7,6],[11,4],[11,6]
# Example 2:

# Input: nums1 = [1,1,2], nums2 = [1,2,3], k = 2
# Output: [[1,1],[1,1]]
# Explanation: The first 2 pairs are returned from the sequence: [1,1],[1,1],[1,2],[2,1],[1,2],[2,2],[1,3],[1,3],[2,3]



# class Solution:
#     def kSmallestPairs(self, nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
        
 
#         maxheap = []
#         for i in range(len(nums1)):
#             for j in range(len(nums2)):
#                 heapq.heappush(maxheap, (-(nums1[i] + nums2[j]), nums1[i], nums2[j]))
#                 if len(maxheap) > k:
#                     heapq.heappop(maxheap)
        
#         result = []
#         while maxheap:
#             _, n1, n2 = heapq.heappop(maxheap)
#             result.append((n1, n2))
        
#         return result

class Solution:
    def kSmallestPairs(self, nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
       
        m = len(nums1)
        n = len(nums2)

        ans = []
        visited = set()
        #similar to layer by layer

        #start off with adding the first from both
        #because we know they must be teh lowest sum
        minHeap = [(nums1[0] + nums2[0], (0, 0))]
        visited.add((0, 0))

        while k > 0 and minHeap:
            _, (i, j) = heappop(minHeap)
            #our heap will handle which one to use 
            ans.append([nums1[i], nums2[j]])
            #get the next from nums1
            if i + 1 < m and (i + 1, j) not in visited:
                heappush(minHeap, (nums1[i + 1] + nums2[j], (i + 1, j)))
                visited.add((i + 1, j))
            #and get thenext from nums2
            if j + 1 < n and (i, j + 1) not in visited:
                heappush(minHeap, (nums1[i] + nums2[j + 1], (i, j + 1)))
                visited.add((i, j + 1))
            k = k - 1

        return ans

#use vistied
#     We start at (0, 0) because it has the smallest sum.

# From (0, 0), we add:
# - (1, 0) → sum 9
# - (0, 1) → sum 5
# 2. Where do duplicates happen?
# Suppose we eventually process (1, 1).

# We could have reached (1, 1) in TWO ways:
# Path 1: Move down, then right
# (0,0)
# (1,0)
# (1,1)



# Path 2: Move right, then down
# (0,0)
# (0,1)
# (1,1)