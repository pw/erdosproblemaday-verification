# Emit base graphs (connected cubic, n=4..12) with cycle data for the C search.
import subprocess, sys, networkx as nx
out=open('bases.txt','w'); count=0
for n in range(4,13,2):
    g6=subprocess.run(['nauty-geng','-cq','-d3','-D3',str(n)],capture_output=True,text=True).stdout.split()
    for s in g6:
        G=nx.from_graph6_bytes(s.encode())
        # BFS order
        order=list(nx.bfs_tree(G,0)); pos={v:i for i,v in enumerate(order)}
        G=nx.relabel_nodes(G,pos)
        nb={v:sorted(G[v]) for v in G}
        cyc=[c for c in nx.simple_cycles(G)]
        out.write(f"G {n} {len(cyc)} {s}\n")
        for v in range(n): out.write(' '.join(map(str,nb[v]))+'\n')
        for c in cyc:
            out.write(str(len(c))+' '+' '.join(map(str,c))+'\n')
        count+=1
print('bases',count)
