# You are given an integer n representing the number of nodes in a graph, labeled from 0 to n - 1.

# You are also given an integer array nums of length n sorted in non-decreasing order, and an integer maxDiff.

# An undirected edge exists between nodes i and j if the absolute difference between nums[i] and nums[j] is at most maxDiff (i.e., |nums[i] - nums[j]| <= maxDiff).

# You are also given a 2D integer array queries. For each queries[i] = [ui, vi], determine whether there exists a path between nodes ui and vi.

# Return a boolean array answer, where answer[i] is true if there exists a path between ui and vi in the ith query and false otherwise.

 

# Example 1:

# Input: n = 2, nums = [1,3], maxDiff = 1, queries = [[0,0],[0,1]]

# Output: [true,false]

# Explanation:

# Query [0,0]: Node 0 has a trivial path to itself.
# Query [0,1]: There is no edge between Node 0 and Node 1 because |nums[0] - nums[1]| = |1 - 3| = 2, which is greater than maxDiff.
# Thus, the final answer after processing all the queries is [true, false].
# Example 2:

# Input: n = 4, nums = [2,5,6,8], maxDiff = 2, queries = [[0,1],[0,2],[1,3],[2,3]]

# Output: [false,false,true,true]

class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[bool]:
        #n nujber of nodes 
        #nums sorted in ascending order 
        #maxdiff int
        #i and j are adjacnt if abs diff with nums i and nums j is at most maxdiff

        #we dont jhave to do adjaceny and then dfs because its sorted
        #we can jsut check the components
        # 0 ---- 1     2     3
        # 1      3     6    10
#         nums = [1, 3, 6, 10]
# maxDiff = 3

# Component 1: [0, 1, 2]
# Component 2: [3]

        component = [0] * n
        comp_id = 0

        for i in range(1, n):
            # If consecutive nodes are too far apart,
            # we cannot cross this gap so this is adifferent component
            if nums[i] - nums[i - 1] > maxDiff:
                comp_id += 1

            component[i] = comp_id

        result = []

        for u, v in queries:
            result.append(component[u] == component[v])

        return result

# #         Complexity
# # - Building components: \(O(n)\)
# # - Answering each query: \(O(1)\)
# # - Total: \(O(n + q)\) time
# # - Space: \(O(n)\)
# class Solution:
#     def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[bool]:

#         # Build adjacency matrix
#         adj = [[False] * n for _ in range(n)]

#         for i in range(n):
#             for j in range(i + 1, n):
#                 if abs(nums[i] - nums[j]) <= maxDiff:
#                     adj[i][j] = True
#                     adj[j][i] = True

#         # Recursive DFS
#         def dfs(node, target, visited):
#             if node == target:
#                 return True

#             visited[node] = True

#             for neighbor in range(n):
#                 if adj[node][neighbor] and not visited[neighbor]:
#                     if dfs(neighbor, target, visited):
#                         return True

#             return False

#         result = []

#         for u, v in queries:
#             visited = [False] * n
#             result.append(dfs(u, v, visited))

#         return result