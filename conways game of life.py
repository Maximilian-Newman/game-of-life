# Conways game of life

# rules:

# if there is a grid of cells that each can be 'alive' or 'dead'.

# each cell has 8 'neighbors'

# with each generation, these changes happen:

# 1. Any live cell with fewer than 2 living neighbors dies, as if by "underpopultion"
# 2. Any live cell with 2 or 3 living neighbors lives on to the next generation
# 3. Any live cell with more than 3 neighbors dies, as if by "overpopulation"
# 4. Any dead cell with exactly 3 neighbors becomes a live cell, as if "by reproduction"


# this program can load .bim files (MaxCloud Binary Image), use other MaxCloud tools to create them


import turtle
import copy
import os


ROOT_PATH = os.path.dirname(__file__) + "/game of life starts/"
try:
    os.mkdir(ROOT_PATH)
except:
    pass

turtle.hideturtle()
turtle.speed(0)
turtle.penup()
turtle.tracer(False)

cell_turtles = []
cell_data = []

HEIGHT = 0
WIDTH = 0

def initGame(height, width, pixelsize, data):
    global HEIGHT
    global WIDTH
    global cell_data
    global cell_turtles
    HEIGHT = height
    WIDTH = width
    cell_data = copy.deepcopy(data)
    for a in range(0, height):
        rowTurtles = []
        for b in range(0, width):
            t = turtle.Turtle()
            t.penup()
            t.speed(0)
            t.shape("square")
            t.turtlesize(pixelsize / 20, pixelsize / 20, 1)
            t.goto((b - int(width/2) ) *(pixelsize+2), (-a + int(height/2) ) *(pixelsize+2))
            rowTurtles.append(t)
        cell_turtles.append(rowTurtles)
    turtle.update()


def displayUpdate():
    global HEIGHT
    global WIDTH
    global cell_data
    global cell_turtles

    for a in range(0, HEIGHT):
        for b in range(0, WIDTH):
            if cell_data[a][b] == True:
                cell_turtles[a][b].color("light gray")
            else:
                cell_turtles[a][b].color("black")
    turtle.update()
    

def readCell(x, y): # must say that cells off the board are dead, as well as reading from the data
    global cell_data
    global HEIGHT
    global WIDTH

    if x < 0 or y < 0 or x >= WIDTH or y >= HEIGHT:
        return False
    else:
        return cell_data[y][x]

def count_adjecent_alive_cells(x, y):
    global cell_data
    global HEIGHT
    global WIDTH
    
    count = 0
    
    if readCell(x+1, y) == True:
        count += 1
    if readCell(x-1, y) == True:
        count += 1
        
    if readCell(x, y+1) == True:
        count += 1
    if readCell(x+1, y+1) == True:
        count += 1
    if readCell(x-1, y+1) == True:
        count += 1
    
    if readCell(x, y-1) == True:
        count += 1
    if readCell(x+1, y-1) == True:
        count += 1
    if readCell(x-1, y-1) == True:
        count += 1
    
    return count

def simulate_generation():
    global HEIGHT
    global WIDTH
    global cell_data
    global cell_turtles



    next_cell_data = copy.deepcopy(cell_data)

    for y in range(0, HEIGHT):
        for x in range(0, WIDTH):
            #input("press enter ")
            #displayUpdate()
            adjacentLiving = count_adjecent_alive_cells(x, y)
            
            if readCell(x, y) == True:
                #print(cell_data)
                #print(x, y, adjacentLiving)
                if adjacentLiving < 2:
                    #print(cell_data)
                    next_cell_data[y][x] = 0
                    #print(cell_data)
                if adjacentLiving > 3:
                    next_cell_data[y][x] = 0
            else:
                if adjacentLiving == 3:
                    next_cell_data[y][x] = 1
                

    cell_data = copy.deepcopy(next_cell_data)
    displayUpdate()









for i in range(10):
    print()

print("Conways game of life")
print()
files = os.listdir(ROOT_PATH)
try:
    files.remove(".DS_Store") # hidden file added to each folder by MacOS
except:
    pass

loaded = False

while loaded == False:
    
    if len(files) > 0:
        print("Your files:")
        for i in range(0, len(files)):
            print(str(i+1) + ". " + files[i])

        print()
        print("Enter the number corresponding to the file you want to load.")
        try:
            fNum = int(input("Enter here: "))
            if fNum > 0 and fNum <= len(files):
                print()
                try:
                    print(ROOT_PATH + files[fNum-1])
                    file = open(ROOT_PATH + files[fNum-1], "r")
                    img = file.read()
                    file.close()

                    try:
                        print("Loading, please wait...")
                        img = img.split(",")
                        width = int(img[0])
                        height = int(img[1])
                        img.pop(0)
                        img.pop(0)
                        data = []
                        
                        for y in range(0, height):
                            row = []
                            for x in range(0, width):
                                row.append(int(img[width*y + x]))
                                
                            data.append(row)

                        initGame(height, width, 15, data)
                        displayUpdate()
                        loaded = True

                    except:
                        print()
                        print("Failed to process file")
                except:
                    print()
                    print("Failed to open file")
            else:
                print()
                print("Your input must be between 1 and " + str(len(files)))
        except:
            print()
            print("Your input must be an integer")


    else:
        print("You have no files currently loaded. Please put a .bim file on the 'game of life starts' folder, so that it can be loaded")
        
        data = [ [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 1, 1, 1, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0] ]

        initGame(5, 5, 20, data)
        displayUpdate()
        loaded = True
    for i in range(5):
        print()

generations = 0
while True:
    print("Generations passed: " + str(generations))
    #input("press enter to continue ")
    simulate_generation()
    generations += 1

