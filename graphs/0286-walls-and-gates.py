# You are given a m x n 2D grid initialized with these three possible values.

# -1 - A wall or an obstacle.
# 0 - A gate.
# INF - Infinity means an empty room. We use the value 231 - 1 = 2147483647 to represent INF as you may assume that the
#  distance to a gate is less than 2147483647.
# Fill each empty room with the distance to its nearest gate. If it is impossible to reach a gate, it should be filled with INF.

# Example: 

# Given the 2D grid:

# INF  -1  0  INF
# INF INF INF  -1
# INF  -1 INF  -1
#   0  -1 INF INF
# After running your function, the 2D grid should be:

#   3  -1   0   1
#   2   2   1  -1
#   1  -1   2  -1
#   0  -1   3   4




class Solution:
    def wallsAndGates(self, rooms: List[List[int]]) -> None:
        """
        Do not return anything, modify rooms in-place instead.
        """
        #Layered BFS
        ROWS, COLS = len(rooms), len(rooms[0])
        visit = set()
        q = deque()

        def addCell(r,c):
            if (
                min(r,c) < 0 or r == ROWS or c == COLS
                or (r,c) in visit
                or rooms[r][c] == -1
            ):
                return
            
            visit.add((r,c))
            q.append((r,c))
        
        #Seed Gate:
        for r in range(ROWS):
            for c in range(COLS):
                if rooms[r][c] == 0:
                    visit.add((r,c))
                    q.append((r,c))
        
        distance = -1
        while q:
            distance += 1
            for _ in range(len(q)):
                r,c = q.popleft()
                rooms[r][c] = distance
                addCell(r+1,c)
                addCell(r-1,c)
                addCell(r,c+1)
                addCell(r,c-1)



            
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid)
        cols = len(grid)

        #find distance to nearest gate = 0
        #use multi source bfs

        def addCell(r,c):
            #not wall
            if r < 0 or c < 0 or r >= rows or c >= rows or (r,c) in visit or grid[r][c] == -1:
                return
            
            visit.add((r,c))
            q.append((r,c))
            
            
        visit = set()
        q = deque()
        #multi source bfs
        #step 1 collect all the starting positives , in this case its 0s 
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r,c))
                    visit.add((r,c))
        dist = 0
        while q :
            for i in range(len(q)):
                r,c = q.popleft()
                grid[r][c] = dist
                addCell(r + 1, c)
                addCell(r - 1, c)
                addCell(r, c + 1)
                addCell(r, c - 1)
            dist += 1
        
        

