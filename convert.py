def load_grid_from_file(filename):
    grid = []
    with open(filename, "r") as f:
        for line in f:
            row_chars = line.strip()
            if not row_chars:
                continue
            
            row = []
            for char in row_chars:
                row.append(int(char))
            grid.append(row)
    return grid