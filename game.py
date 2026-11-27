import pygame
pygame.init()

class Board():
    def __init__(self):
        self.board = []                                                                                                                                
        self.board_collumns = 8
        self.board_rows = 8


class Cell():
    def __init__(self, value, x, y):
        self.value = value
        self.x = x
        self.y = y

    def __repr__(self):
        return f"(({self.x}, {self.y}) = {self.value})"

    def return_neighbours(self):
        neighbours = []
        maxcol = board.board_collumns - 1
        maxrow = board.board_rows - 1

        moves = [(-1,0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1)]

        for move in moves:
            x = move[0]
            y = move[1]
            accuall_x = self.x + x
            accuall_y = self.y + y

            if (accuall_x >= 0 and accuall_x <= maxcol) and (accuall_y >= 0 and accuall_y <= maxrow):
                neighbours.append((accuall_x, accuall_y))

        return neighbours

    def execute_code(self):
        alive = 0
        neighbours = self.return_neighbours()
        temp = []
        for v in neighbours:
            temp.append(board.board[v[1]][v[0]])


        for n in temp:
            if n.value == 1:
                alive += 1

        if alive > 3 and self.value == 1:
            return 0

        elif alive < 2:
            return 0   

        elif (alive == 2 or alive == 3) and self.value == 1:
            return 1                            
                  
        elif alive == 3 and self.value == 0:              
            return 1  

        return 0


class Game():
    def __init__(self, rows, fps):
        self.running = True

        self.screenx = 1000
        self.screeny = 1000
        self.tilesize = self.screenx/rows

        self.fps = fps
        self.screen = pygame.display.set_mode((self.screenx, self.screeny))
        self.clock = pygame.Clock()

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            board.board = self.execute()
            self.draw_rects()
            self.clock.tick(self.fps)
            pygame.display.update()
        
    def draw_rects(self):
        y = 0
        for row in board.board:
            x = 0
            for cell in row:
                value = cell.value
                color_table = {0:(0,0,0), 1:(255,255,255)}
                color = color_table[value]
                rect = pygame.Rect((x * self.tilesize ,y * self.tilesize), (self.tilesize, self.tilesize))
                pygame.draw.rect(self.screen, (color), rect)
                x += 1

            x = 0
            y += 1
        
    def execute(self):
        buffer = []
        y = 0
        for row in board.board:
            listed = []
            x = 0
            for cell in row:
                listed.append(Cell(cell.execute_code(), x, y))
                x += 1

            y += 1
            buffer.append(listed)

        return buffer

board = Board()
def convert_grid(grid):
    y_ = 0                                           
    for row in grid:                                 
        x_ = 0                                       
        for number in row:                           
            grid[y_][x_] = Cell(grid[y_][x_], x_, y_)
            x_ += 1                                  
        y_ += 1    

    return grid                                  

def setup_and_run(grid, fps):
    global board
    grid = convert_grid(grid)

        
    board.board = grid
    board.board_rows = len(grid)
    board.board_collumns = len(grid[0])

    game = Game(board.board_rows, fps)
                    
    game.run()
    pygame.quit()

