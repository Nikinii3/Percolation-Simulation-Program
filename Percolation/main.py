import random
import sys
from datetime import datetime

def generate_grid(rows, cols):
    grid = []
    for _ in range(rows):
        row = []
        for _ in range(cols):
            if random.random() < 0.7:  # 70% chance of having a number
                row.append(random.randint(10, 99))  # 2 digits random numbers
            else:
                row.append(None)  # empty cell
        grid.append(row)
    return grid

def check_percolation(column):
    for cell in column:
        if cell is None:
            return "NO"  # Percolation not possible
    return "OK"  # Percolation possible

def print_grid(grid):
    for row in grid:
        print(" ".join(str(cell) if cell is not None else ' ' for cell in row))

def generate_html(grid, results):
    html_content = "<html><head><title>Percolation Grid</title></head><body><table border='1'>"
    for row in grid:
        html_content += "<tr>"
        for cell in row:
            html_content += f"<td>{cell if cell is not None else ''}</td>"
        html_content += "</tr>"
    html_content += "<tr>"
    for cell2 in results:
        html_content += f"<td>{cell2}</td>"
    html_content += "</tr>"
    html_content += "</table></body></html>"
    return html_content

def main():
    if len(sys.argv) < 2 or sys.argv[1] != "perc":
        print("Invalid command. Please use 'perc' followed by grid dimensions to run the program.")
        return

    dimensions_input = sys.argv[2] if len(sys.argv) > 2 else "5x5"
    rows, cols = map(int, dimensions_input.split('x'))

    if rows < 3 or cols < 3 or rows > 9 or cols > 9:
        print("Error: Grid dimensions must be between 3x3 and 9x9.")
        return

    grid = generate_grid(rows, cols)

    # Print grid
    print("\nGenerated Grid:")
    print_grid(grid)

    # Check percolation for each column
    results = []
    for col in range(cols):
        column = [grid[row][col] for row in range(rows)]
        results.append(check_percolation(column))

    # Print percolation status for each column
    print("\nPercolation Status:")
    print(" ".join(results))

    # Write results to a text file
    timestamp = datetime.now().strftime("%Y_%m_%d_%H%M%S")
    txt_filename = f"{timestamp}.txt"
    with open(txt_filename, 'w') as txt_file:
        txt_file.write("Generated Grid:\n")
        for row in grid:
            txt_file.write(" ".join(str(cell) if cell is not None else ' ' for cell in row))
            txt_file.write("\n")
        txt_file.write("\nPercolation Status:\n")
        txt_file.write(" ".join(results))

    print(f"\nResults written to {txt_filename}")

    # Write HTML file
    html_content = generate_html(grid, results)
    html_filename = f"{timestamp}.html"
    with open(html_filename, 'w') as html_file:
        html_file.write(html_content)

    print(f"\nHTML file generated: {html_filename}")

if __name__ == "__main__":
    main()
