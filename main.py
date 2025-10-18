from random import randint
from time import *

print()
print("  ┌────────────────── INSTRUCTIONS ──────────────────┐")
print("  │ There are fifteen mines hidden in the 10x10 grid │")
print("  │ Each numbered tile shows how many mines are near │")
print("  │ Enter coordinates to reveal a tile               │")
print("  │ Enter 'f' to flag a tile (to indicate a mine)    │")
print("  │ Reveal every tile to win, but avoid the mines!   │")
print("  └──────────────────────────────────────────────────┘")
print()

def game():
    start = int(time())
    print("  ********************* NEW GAME *********************\n")
    # Create empty "grid" (represented by nested arrays)
    def gen_grid(size):
        grid = []
        for i in range(size):
            grid.append([])
            for x in range(size):
                grid[i].append(" ")
        return grid

    def add_mines(grid, mines):
        for i in range(mines):
            # Keeps trying random coordinates until an empty tile is found - mine is place there and loop exited
            while True:
                a = randint(0, len(grid) - 1)
                b = randint(0, len(grid) - 1)
                if grid[a][b] != "X":
                    grid[a][b] = "X"
                    break
                
    # Add numbers to indicate number of mines in neighbouring tiles
    def add_nums(display, grid):
        size = len(grid)
        for i in range(size):
            for x in range(size):
                if grid[i][x] != "X":
                    check = [(i - 1, x - 1),
                             (i - 1, x),
                             (i - 1, x + 1),
                             (i, x - 1),
                             (i, x + 1),
                             (i + 1, x - 1),
                             (i + 1, x),
                             (i + 1, x + 1)]
                    mine_count = 0
                    for a in check:
                        if a[0] > -1 and a[1] > -1:
                            if a[0] < size and a[1] < size:
                                if grid[a[0]][a[1]] == "X":
                                    mine_count += 1
                    grid[i][x] = mine_count
        flag = 1
        while flag:
            row = randint(0, 9)
            col = randint(0, 9)
            if grid[row][col] == 0:
                reveal(display, grid, row, col)
                flag = 0
                
    def display(grid):
        print("                           X →                  \n")
        print("          1   2   3   4   5   6   7   8   9   10 ")
        print("        ┌───┬───┬───┬───┬───┬───┬───┬───┬───┬───┐")
        for i in range(len(grid)):
            if i == 5:
                print("   ↓ ", str(i+1), "│", end = " ")
            elif i < 9:
                print("     ", str(i+1), "│", end = " ")
            else:
                print("    ", str(i+1), "│", end = " ")
            for x in grid[i]:
                print(x, end = " │ ")
            if i == 4:
                print("\n   Y    ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤")
            elif i < 9:
                print("\n        ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤")
            else:
                print("\n        └───┴───┴───┴───┴───┴───┴───┴───┴───┴───┘")

    # Reveal whether the selected tile has a mine, a number, or is empty
    # If empty, nearby empty tiles are also revealed
    def reveal(display, grid, row, col, done_list = []):
#        print(row, col)
        if row < 0 or col < 0:
            raise AttributeError()
        display[row][col] = grid[row][col]
        if display[row][col] == 0:
            check = [(row - 1, col - 1),
                     (row - 1, col),
                     (row - 1, col + 1),
                     (row, col - 1),
                     (row, col + 1),
                     (row + 1, col - 1),
                     (row + 1, col),
                     (row + 1, col + 1)]
            for a in check:
                if a[0] > -1 and a[1] > -1:
                    if a[0] < len(display) and a[1] < len(display):
                        if grid[a[0]][a[1]] != "X":
                            if a not in done_list:
                                done_list.append(a)
                                reveal(display, grid, a[0], a[1], done_list)
            
    # Flag tile to indicate presence of a mine
    def flag(display):
        while True:
            print("  ****** Flag or unflag a tile ******")
            col = input("  Enter X (1-10): ")
            row = input("  Enter Y (1-10): ")
            try:
                col = int(col) - 1
                row = int(row) - 1
                if display[row][col] != "F":
                    display[row][col] = "F"
                else:
                    display[row][col] = " "
                break
            except:
                print("  Coordinates must be between 1 and 10 and must be integers")

    # Check if player has uncovered all the mines
    def check(display, grid):
        complete = True
        for i in range(len(grid)):
            for x in range(len(grid)):
                if grid[i][x] != "X":
                    if display[i][x] != grid[i][x]:
                        complete = False
        return complete
    
    display_grid = gen_grid(10)
    grid = gen_grid(10)
    add_mines(grid, 15)
    add_nums(display_grid, grid)
#    display(grid)
#    print()
    display(display_grid)
    
    while True:
        if check(display_grid, grid):
            print("\n  ******** WELL DONE! You located every mine! ********\n")
            end = int(time())
            time_taken = end - start
            if time_taken < 60:
                print("  You took:", time_taken, "seconds\n")
            else:
                mins = time_taken // 60
                sec = time_taken % 60
                print("  You took:", mins, "minutes and", sec, "seconds\n")
            sleep(1)
            game()
            display(grid)
        col = input("\n  Enter X (1-10): ")
        if col.lower() != "f":
            row = input("  Enter Y (1-10): ")
        try:
            col = int(col) - 1
            row = int(row) - 1
            print()
            reveal(display_grid, grid, row, col)
            if grid[row][col] == "X":
                display(grid)
                print("\n  ********* GAME OVER! You uncovered a mine! *********\n\n")
                sleep(1)
                game()
            else:
                display(display_grid)
        except:
            if str(col).isalpha():
                if col.lower() == "f":
                    print()
                    flag(display_grid)
                    print()
                    display(display_grid)
                else:
                    print()
                    print("  Must only enter integers, or 'f' to flag a tile")
            elif str(row).isalpha():
                if row.lower() == "f":
                    print()
                    flag(display_grid)
                    print()
                    display(display_grid)
                else:
                    print("\n  Must only enter integers, or 'f' to flag a tile")
            else:
                print("  Coordinates must be between 1 and 10")

                
game()
