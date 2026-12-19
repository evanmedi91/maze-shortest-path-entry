# Shortest S->E path in each grid maze, or -1 when E is unreachable.
# Breadth-first search over a wall-bordered copy of the grid: the border
# makes every neighbour index safe with no edge checks, and a visited
# cell is overwritten with '#' so one byte test rejects walls and
# revisits alike.  The queue is a plain list read through a head index,
# and each pass over it expands exactly one BFS level, so the distance
# at which E first appears as a neighbour is the shortest path, in moves.
import os


def solve(maze):
    lines = maze.split(b"\n")
    width = len(lines[0]) + 2  # padded row width, border included
    wall = b"#" * width
    grid = bytearray(
        wall + b"".join(b"#" + line + b"#" for line in lines) + wall)
    start = grid.index(83)   # 'S'
    target = grid.index(69)  # 'E'
    grid[start] = 35         # mark visited as a wall
    queue = [start]
    append = queue.append
    head = 0
    distance = 0
    while head < len(queue):
        distance += 1
        end = len(queue)
        while head < end:
            pos = queue[head]
            head += 1
            n = pos - 1
            if n == target:
                return distance
            if grid[n] != 35:
                grid[n] = 35
                append(n)
            n = pos + 1
            if n == target:
                return distance
            if grid[n] != 35:
                grid[n] = 35
                append(n)
            n = pos - width
            if n == target:
                return distance
            if grid[n] != 35:
                grid[n] = 35
                append(n)
            n = pos + width
            if n == target:
                return distance
            if grid[n] != 35:
                grid[n] = 35
                append(n)
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(n for n in os.listdir(in_dir) if n.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answers = [str(solve(maze)) for maze in data.rstrip(b"\n").split(b"\n\n")]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
