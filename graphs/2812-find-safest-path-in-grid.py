# You are given a 0-indexed 2D matrix grid of size n x n, where (r, c) represents:

# A cell containing a thief if grid[r][c] = 1
# An empty cell if grid[r][c] = 0
# You are initially positioned at cell (0, 0). In one move, you can move to any adjacent cell in the grid, including cells containing thieves.

# The safeness factor of a path on the grid is defined as the minimum manhattan distance from any cell in the path to any thief in the grid.

# Return the maximum safeness factor of all paths leading to cell (n - 1, n - 1).

# An adjacent cell of cell (r, c), is one of the cells (r, c + 1), (r, c - 1), (r + 1, c) and (r - 1, c) if it exists.

# The Manhattan distance between two cells (a, b) and (x, y) is equal to |a - x| + |b - y|, where |val| denotes the absolute value of val.

 

# Example 1:


# Input: grid = [[1,0,0],[0,0,0],[0,0,1]]
# Output: 0
# Explanation: All paths from (0, 0) to (n - 1, n - 1) go through the thieves in cells (0, 0) and (n - 1, n - 1).
# Example 2:


# Input: grid = [[0,0,1],[0,0,0],[0,0,0]]
# Output: 2
# Explanation: The path depicted in the picture above has a safeness factor of 2 since:
# - The closest cell of the path to the thief at cell (0, 2) is cell (0, 0). The distance between them is | 0 - 0 | + | 0 - 2 | = 2.
# It can be shown that there are no other paths with a higher safeness factor.


from collections import deque
import heapq


class Solution:
    def maximumSafenessFactor(self, grid: List[List[int]]) -> int:
        #1 is theif
        #0 is empty

        #start at 0 0   
        #adjacent any
        #safnesssfactor  of a path is minimum manhattan from any cell in psth to any theif in grid

        #return max safness factor of all paths leading to end

        n = len(grid)
        def in_bounds(r, c):
            return 0 <= r < n and 0 <= c < n
    
        def precompute(): #for every singlecell do multisource bfs to find shortest distnace
            #to thieves

            q = deque()
            min_dist = {}

            for r in range(n):
                for c in range(n):
                    if grid[r][c] == 1:
                        q.append((r, c, 0))  # (row, col, distance)
                        min_dist[(r, c)] = 0

            while q :
                r,c,d = q.popleft()
                #now go through neighbours to calculate dist
                nei = [[r+1,c], [r-1,c], [r,c+1], [r,c-1]]
                for r2,c2 in nei:
                    #if this has not already been computed
                    if (r2, c2) not in min_dist and in_bounds(r2, c2):
                        min_dist[(r2, c2)] = d + 1
                        q.append((r2, c2, d + 1))
            return min_dist

        min_dist = precompute()

        maxheap = [(-min_dist[(0,0)],0,0)] #dist, row and col

        visit = set()
        visit.add((0,0))
        while maxheap:
            d, r, c =   heapq.heappop(maxheap)
            d = -d  # convert back to positive safeness factor
            #the distance will be the minimum we saw so far 
            #this is for the greedy approach, e.g 1->2
            #                                     4
            #at 1 we have (2,..) or (4,..) we choose 2

            if (r, c) == (n-1, n-1):
                return d

            nei = [[r+1,c], [r-1,c], [r,c+1], [r,c-1]]
            for r2, c2 in nei:
                if in_bounds(r2, c2) and (r2, c2) not in visit:
                    visit.add((r2, c2))
                    #min(current safeness factor, safeness factor of the next cell)
                    heapq.heappush(maxheap, (-min(d, min_dist[(r2, c2)]), r2, c2))

            

# Approach: Multi-source BFS + Modified Dijkstra (Max-Heap)

# Step 1: Multi-source BFS
# Start BFS from all thieves (grid[r][c] == 1) simultaneously.
# Calculate each cell's minimum Manhattan distance to its nearest thief.
# Store these distances in min_dist.

# Step 2: Modified Dijkstra using a Max-Heap
# Start at (0,0) with its safeness factor.
# Always explore the path with the highest current minimum safeness first.
# For each neighbor, calculate:
# min(current path safeness, neighbor's safeness).
# Use a max-heap to prioritize paths with the highest minimum safeness.
# Use visited to avoid processing cells more than once.

# Step 3: Return when reaching (n-1,n-1).
# Since the max-heap processes the highest safeness paths first,
# the first time we reach the destination gives the maximum safeness factor.

# Time: O(n^2 log(n^2)) = O(n^2 log n)
# Space: O(n^2)

# \(O(n^2)\)
# while q:    r, c, d = q.popleft()



# - There are \(n^2\) cells.
# - Each cell is visited and added to the queue at most once.
# - Each cell checks 4 neighbors (constant work).

# while maxheap:
#     d, r, c = heapq.heappop(maxheap)