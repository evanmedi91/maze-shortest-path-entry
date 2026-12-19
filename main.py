# Shortest S->E path in each grid maze, or -1 when E is unreachable.
# Breadth-first search over a wall-bordered copy of the grid: the border
# makes every neighbour index safe with no edge checks, and a visited
# cell is overwritten with '#' so one byte test rejects walls and
# revisits alike.  The queue is a plain list read through a head index.
import os
def solve(maze):
    lines=maze.split(b"\n"); W=len(lines[0])+2
    wall=b"#"*W
    grid=bytearray(wall+b"".join(b"#"+line+b"#" for line in lines)+wall)
    start=grid.index(83); target=grid.index(69)
    grid[start]=35
    queue=[start]; append=queue.append; head=0; dist=0; g=grid
    while head<len(queue):
        dist+=1; end=len(queue)
        while head<end:
            pos=queue[head]; head+=1
            n=pos-1
            if n==target: return dist
            if g[n]!=35: g[n]=35; append(n)
            n=pos+1
            if n==target: return dist
            if g[n]!=35: g[n]=35; append(n)
            n=pos-W
            if n==target: return dist
            if g[n]!=35: g[n]=35; append(n)
            n=pos+W
            if n==target: return dist
            if g[n]!=35: g[n]=35; append(n)
    return -1
def main():
    in_dir=os.environ.get("MAKEFUN_INPUT_DIR","/input"); out_dir=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
    name=next(n for n in os.listdir(in_dir) if n.endswith(".in"))
    data=open(os.path.join(in_dir,name),"rb").read()
    ans=[str(solve(m)) for m in data.rstrip(b"\n").split(b"\n\n")]
    os.makedirs(out_dir,exist_ok=True); open(os.path.join(out_dir,name[:-3]+".out"),"w").write("\n".join(ans)+"\n")
if __name__=="__main__": main()
