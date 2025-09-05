import tkinter as tk
import queue
import copy

ROOT_DIR = ""
COST = 1

class Node():
    def __init__(self, state, parent, actions, cost):
        self.state = state
        self.parent = parent
        self.actions = actions
        self.cost = cost

def main():
    root = tk.Tk()
    main_frame = tk.Frame()
    main_frame.pack()

    with open(f"{ROOT_DIR}maze1.txt") as file:
        inital_state = [[char for char in line.strip()] for line in file]

    x_start, y_start = findChar(inital_state, "s")
    x_end, y_end = findChar(inital_state, "e")

    displayMaze(inital_state, main_frame)

    def search():
        inital_state[x_start][y_start] = "o"
        inital_node = Node(inital_state, None, findActions(inital_state, x_start, y_start), COST)
        # frontier = [inital_node]

        frontier = queue.Queue()
        frontier.put(inital_node)

        explored = []

        # while(len(frontier)):  
        while(frontier.qsize()):
            # node = frontier.pop()

            node = frontier.get()

            for widget in main_frame.winfo_children():
                widget.destroy()

            displayMaze(node.state, main_frame)
            yield

            x , y = findChar(node.state,"o")

            # check if node's state reached goal if on end coords
            if (x,y) ==  (x_end, y_end): 
                break
            else:
                explored.append((x, y))

            for action in node.actions:
                new_state = copy.deepcopy(node.state)

                new_state[x][y] = "x"

                if action == "up":
                    if (x-1,y) in explored:
                        continue

                    new_state[x-1][y] = "o"
                    # frontier.append(Node(new_state, node, findActions(new_state, x-1, y), COST))
                    frontier.put(Node(new_state, node, findActions(new_state, x-1, y), COST))
                    yield

                elif action == "down":
                    if (x+1,y) in explored:
                        continue

                    new_state[x+1][y] = "o"
                    # frontier.append(Node(new_state, node, findActions(new_state, x+1, y), COST))
                    frontier.put(Node(new_state, node, findActions(new_state, x+1, y), COST))
                    yield

                elif action == "left":
                    if (x,y-1) in explored:
                        continue

                    new_state[x][y-1] = "o"
                    # frontier.append(Node(new_state, node, findActions(new_state, x, y-1), COST))
                    frontier.put(Node(new_state, node, findActions(new_state, x, y-1), COST))
                    yield

                elif action == "right":
                    if (x,y+1) in explored:
                        continue

                    new_state[x][y+1] = "o"
                    # frontier.append(Node(new_state, node, findActions(new_state, x, y+1), COST))
                    frontier.put(Node(new_state, node, findActions(new_state, x, y+1), COST))
                    yield

    search_generator = search()
    def step():
        try:
            next(search_generator)
            root.after(1, step)
        except StopIteration:
            pass
    
    step()

    root.mainloop()

def findActions(state_array, i, j):
    actions = []
    rows = len(state_array)
    cols = len(state_array[0])

    if i + 1 < rows and state_array[i+1][j] != "#": # down
        actions.append("down")

    if i - 1 >= 0 and state_array[i-1][j] != "#": # up
        actions.append("up")

    if j + 1 < cols and state_array[i][j+1] != "#": # right
        actions.append("right")

    if j - 1 >= 0 and state_array[i][j-1] != "#": # left
        actions.append("left")

    return actions

def findChar(state_array, char):
    for i in range(0, len(state_array)):
        for j in range(0, len(state_array[0])):
            if state_array[i][j] == char:
                return i, j
    return None

def displayMaze(state_array, main_frame):
    for row in state_array:
        new_line_frame = tk.Frame(main_frame)
        new_line_frame.pack()

        for char in row:
            if char == "#": # wall
                createFrame(new_line_frame,"grey")
            elif char == "s": # start
                createFrame(new_line_frame, "green")
            elif char == "e": # end
                createFrame(new_line_frame,"red")
            elif char == "o": # on space
                createFrame(new_line_frame, "orange")
            elif char == "x": # explored
                createFrame(new_line_frame, "yellow")
            else: # empty
                createFrame(new_line_frame,"white")

def createFrame(past_frame, bc):
    frame = tk.Frame(
        past_frame,
        background=bc,
        borderwidth= 2,
        relief= "groove",
        width=20,
        height=20
    ) 
    frame.pack(side=tk.LEFT)

main()