import heapq

class Node:
    def __init__(self, position, parent=None):
        self.position = position
        self.parent = parent
        self.g = 0
        self.h = 0
        self.f = 0

    def __lt__(self, other):
        return self.f < other.f

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(maze, start, goal):
    open_list = []
    closed_set = set()
    start_node = Node(start)
    goal_node = Node(goal)
    heapq.heappush(open_list, start_node)

    while open_list:
        current = heapq.heappop(open_list)
        closed_set.add(current.position)

        if current.position == goal_node.position:
            path = []
            while current:
                path.append(current.position)
                current = current.parent
            return path[::-1]

        x, y = current.position
        neighbors = [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]

        for next_pos in neighbors:
            if next_pos[0] < 0 or next_pos[1] < 0 or next_pos[0] >= len(maze) or next_pos[1] >= len(maze[0]):
                continue
            if maze[next_pos[0]][next_pos[1]] == 1:
                continue
            if next_pos in closed_set:
                continue

            neighbor = Node(next_pos, current)
            neighbor.g = current.g + 1
            neighbor.h = heuristic(next_pos, goal)
            neighbor.f = neighbor.g + neighbor.h
            heapq.heappush(open_list, neighbor)
    return None

def print_maze(maze, path):
    for i in range(len(maze)):
        for j in range(len(maze[0])):
            if (i, j) in path:
                print("•", end=" ")
            elif maze[i][j] == 1:
                print("█", end=" ")
            else:
                print(".", end=" ")
        print()

maze = [
    [0,1,0,0,0],
    [0,1,0,1,0],
    [0,0,0,1,0],
    [1,1,0,0,0],
    [0,0,0,1,0]
]

start = (0,0)
goal = (4,4)

path = astar(maze, start, goal)

if path:
    print("\nShortest Path Found:\n")
    print_maze(maze, path)
else:
    print("\nNo path exists.")
