import os
from array import array

def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for ent in os.scandir(indir):
        if ent.name.endswith(".in"):
            name = ent.name
            break
    cid = name[:-3]
    with open(os.path.join(indir, name), "rb") as f:
        data = f.read()

    parts = data.split()
    p = 0
    n = int(parts[p]); p += 1
    m = int(parts[p]); p += 1
    q = int(parts[p]); p += 1

    deg = [0] * n
    ep = p
    for _ in range(m):
        u = int(parts[ep])
        ep += 3
        deg[u] += 1
    ep = p
    off = array("I", [0])
    s = 0
    for d in deg:
        s += d
        off.append(s)
    to = [0] * m
    wt = [0] * m
    cursor = off[:]
    for _ in range(m):
        u = int(parts[ep]); v = int(parts[ep + 1]); w = int(parts[ep + 2])
        ep += 3
        j = cursor[u]
        cursor[u] = j + 1
        to[j] = v
        wt[j] = w
    to = array("I", to)
    wt = array("q", wt)

    answers = [-1] * q
    by_src = {}
    base = ep
    for qi in range(q):
        s = int(parts[base + qi * 2])
        t = int(parts[base + qi * 2 + 1])
        if s == t:
            answers[qi] = 0
        else:
            by_src.setdefault(s, []).append((t, qi))

    if m == 0:
        os.makedirs(outdir, exist_ok=True)
        with open(os.path.join(outdir, cid + ".out"), "wb") as f:
            f.write(b"\n".join(str(a).encode() for a in answers) + b"\n")
        return

    from heapq import heappop, heappush

    stamp = 0
    dist_stamp = array("I", [0]) * n
    dist = array("q", [0]) * n

    for s, targets in by_src.items():
        stamp += 1
        need = {}
        hit = {}
        for t, qi in targets:
            need[t] = 1
            hit.setdefault(t, []).append(qi)

        dist_stamp[s] = stamp
        dist[s] = 0
        heap = [(0, s)]
        left = len(need)
        while heap and left:
            d, u = heappop(heap)
            if dist_stamp[u] != stamp or d != dist[u]:
                continue
            if u in need:
                del need[u]
                left -= 1
                for qi in hit[u]:
                    answers[qi] = d
            lo = off[u]
            hi = off[u + 1]
            for ei in range(lo, hi):
                v = to[ei]
                nd = d + wt[ei]
                if dist_stamp[v] != stamp:
                    dist_stamp[v] = stamp
                    dist[v] = nd
                    heappush(heap, (nd, v))
                elif nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))

    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, cid + ".out"), "wb") as f:
        f.write(b"\n".join(str(a).encode() for a in answers) + b"\n")


if __name__ == "__main__":
    main()