import game
import convert

fps = 30
filename = "canon.cgl"
grid = convert.load_grid_from_file(filename)

game.setup_and_run(grid, fps)