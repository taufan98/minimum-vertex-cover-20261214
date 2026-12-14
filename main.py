import os

BIT = [1 << i for i in range(40)]


def mis_cover(n, adj):
    """Minimum vertex cover of a sparse graph, via maximum independent set:
    take every vertex of degree <= 1 into the independent set, otherwise
    branch on a vertex of maximum degree (in the set, or out of it)."""
    closed = [adj[v] | BIT[v] for v in range(n)]

    def f(mask):
        cnt = 0
        while mask:
            m = mask
            bv = -1
            bd = -1
            low = -1
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                m ^= lsb
                d = (adj[v] & mask).bit_count()
                if d <= 1:
                    low = v
                    break
                if d > bd:
                    bd = d
                    bv = v
            if low >= 0:
                cnt += 1
                mask &= ~closed[low]
                continue
            break
        if not mask:
            return cnt
        a = 1 + f(mask & ~closed[bv])
        b = f(mask & ~BIT[bv])
        return cnt + (a if a > b else b)

    return n - f((1 << n) - 1)


def bbmc_cover(n, adj, relabel):
    """Minimum vertex cover via maximum clique on the complement graph:
    bitmask branch and bound with a greedy colouring bound (BBMC)."""
    full = (1 << n) - 1
    if relabel:
        # Order vertices by degree ascending, so the colouring picks the
        # vertices with most complement-neighbours first.
        degs = [a.bit_count() for a in adj]
        order = sorted(range(n), key=degs.__getitem__)
        pos = [0] * n
        for i, v in enumerate(order):
            pos[v] = i
        new = [0] * n
        for i, v in enumerate(order):
            a = adj[v]
            s = 0
            while a:
                b = a & -a
                s |= BIT[pos[b.bit_length() - 1]]
                a ^= b
            new[i] = s
        adj = new
    hadj = [full & ~adj[v] & ~BIT[v] for v in range(n)]
    # Greedy clique in the complement (independent set in the graph) as a
    # first lower bound, taking complement-degree in descending order.
    best = 0
    cand = full
    hdegs = [-h.bit_count() for h in hadj]
    for v in sorted(range(n), key=hdegs.__getitem__):
        if cand >> v & 1:
            best += 1
            cand &= hadj[v]

    def expand(p, depth):
        nonlocal best
        ordered = []
        colors = []
        oa = ordered.append
        ca = colors.append
        color = 0
        rest = p
        while rest:
            color += 1
            avail = rest
            while avail:
                lsb = avail & -avail
                v = lsb.bit_length() - 1
                oa(v)
                ca(color)
                rest ^= lsb
                avail &= ~(hadj[v] | lsb)
        for i in range(len(ordered) - 1, -1, -1):
            if depth + colors[i] <= best:
                return
            v = ordered[i]
            new_p = p & hadj[v]
            if new_p:
                expand(new_p, depth + 1)
            elif depth + 1 > best:
                best = depth + 1
            p &= ~BIT[v]

    expand(full, 0)
    return n - best


def cover(n, adj):
    if n <= 1:
        return 0
    # Split into connected components; each is solved on its own.  This
    # keeps disjoint unions (odd cycles, cliques, isolated vertices) cheap
    # for both searches below.
    rest = (1 << n) - 1
    comps = []
    while rest:
        lsb = rest & -rest
        comp = lsb
        frontier = lsb
        while frontier:
            nb = 0
            f = frontier
            while f:
                b = f & -f
                f ^= b
                nb |= adj[b.bit_length() - 1]
            frontier = nb & rest & ~comp
            comp |= frontier
        comps.append(comp)
        rest &= ~comp
    if len(comps) > 1:
        total = 0
        for comp in comps:
            if comp & (comp - 1) == 0:
                continue  # isolated vertex: never in a minimum cover
            vs = []
            m = comp
            while m:
                b = m & -m
                vs.append(b.bit_length() - 1)
                m ^= b
            pos = [0] * n
            for i, v in enumerate(vs):
                pos[v] = i
            sub = [0] * len(vs)
            for i, v in enumerate(vs):
                a = adj[v] & comp
                s = 0
                while a:
                    b = a & -a
                    s |= BIT[pos[b.bit_length() - 1]]
                    a ^= b
                sub[i] = s
            total += cover(len(vs), sub)
        return total
    sd = 0
    for a in adj:
        sd += a.bit_count()
    if sd < 4 * n:
        return mis_cover(n, adj)
    return bbmc_cover(n, adj, sd <= 7 * n)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = ""
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    bit = BIT
    out = []
    i = 1
    for _ in range(nums[0]):
        n = nums[i]
        m = nums[i + 1]
        i += 2
        adj = [0] * n
        for _ in range(m):
            u = nums[i]
            v = nums[i + 1]
            i += 2
            adj[u] |= bit[v]
            adj[v] |= bit[u]
        out.append(str(cover(n, adj)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(out) + "\n")


main()
