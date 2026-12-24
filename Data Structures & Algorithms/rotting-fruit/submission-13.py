import copy

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        """
        We are given a 2D matrix grid, and each cell has:
        - empty cell, fresh fruit or rotting fruit.

        --> Rotting fruit spreads its influence over to other neighbouring fresh fruits 1 square away, and hence by the minute more fresh fruits become rotten

        --> Return min number of minutes that must elapse until all fruits are rotten

        Ideas:
        - use BFS, and go by breadth increments, slowly taking making more fresh fruits become rotten.
        - If the BFS state finishes, then it signifies that we have no more fresh fruits to corrupt. however, this does not signify that we have no more fresh fruits in the grid! A fresh fruit can be at the very edge and or just > 1 sqaure away from our current reach, hence unreachable from our BFS expanded island. --> In other words, it forms another island in and of itself.
        - So, do final check on the state of the grid and if there are fresh fruits remaining return -1. Otherwise, return the time increments elapsed and that already repesents the minimum time needed to corrupt all fruits.
        """


        ROWS = len(grid)
        COLS = len(grid[0])

        if ROWS == 1 and COLS == 1:
            if grid[0][0] == 1:
                return -1
            return 0

        explored = set()

        def bfs(queue):
            time_elapsed = 0
            #every element in the queue, reprsents 1 layer's units.
            while len(queue) > 0:
                next_layer = []
                
                for current in queue:
                    r,c = current[0], current[1]

                    grid[r][c] = 2 #convert to rotten
                    
                    directions = [(1,0), (-1,0), (0,1), (0,-1)]

                    for direction in directions:
                        r_new, c_new = r+direction[0], c+direction[1]
                        if 0 <= r_new and r_new < ROWS and 0 <= c_new and c_new < COLS:
                            if (r_new, c_new) in explored:
                                continue
                            #only add to the to_append, (new layer) if it is fresh fruit. Cus can expand from there
                            if grid[r_new][c_new] == 1:
                                next_layer.append((r_new, c_new))

                            explored.add((r_new, c_new))

                
                queue = copy.copy(next_layer)
                time_elapsed += 1

            return time_elapsed -1

        #Driver code
        #Find a rotten fruit, then initiate the BFS spread from there.

        time_elapsed = 0

        has_called = False

        queue = []

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    #add to queue of rotting oranges, and spread from there
                    queue.append((r,c))
                    explored.add((r,c))

        if len(queue) > 0:
            time_elapsed = bfs(queue)

        
        #Now check again:
        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) in explored:
                    continue
                if grid[r][c] == 1:
                    return -1

        return time_elapsed


        """
        [2 1 1]
        [1 1 1]
        [0 1 2]
        """
                














            