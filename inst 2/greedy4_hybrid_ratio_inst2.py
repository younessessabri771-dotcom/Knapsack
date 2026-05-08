import time, re

# ─── Chargement de l'instance 2 depuis data_knapsack.txt ────────
with open('data_knapsack.txt', 'r') as f:
    content = f.read()

blocks = content.split('n=')
block  = blocks[2]
W     = int(re.search(r'W=(\d+);', block).group(1))
u_str = re.search(r'u=\[(.*?)\];', block, re.DOTALL).group(1).replace('\t', ' ').split()
w_str = re.search(r'w=\[(.*?)\];', block, re.DOTALL).group(1).replace('\t', ' ').split()
u = [int(x) for x in u_str]
w = [int(x) for x in w_str]
n = len(u)

def greedy_hybrid_ratio(u, w, W, n):
    indices = sorted(range(n), key=lambda i: (u[i] ** 2) / w[i], reverse=True)
    x = [0] * n
    poids_total = 0
    profit_total = 0
    for i in indices:
        if poids_total + w[i] <= W:
            x[i] = 1
            poids_total  += w[i]
            profit_total += u[i]
    return x, profit_total, poids_total

start = time.time()
x, profit, poids = greedy_hybrid_ratio(u, w, W, n)
cpu_time = time.time() - start

print("=" * 55)
print("  Greedy 4 : Hybrid Ratio (u²/w) — Instance 2")
print("=" * 55)
print(f"  Profit total   : {profit}")
print(f"  Poids total    : {poids} / {W}")
print(f"  Objets choisis : {sum(x)} / {n}")
print(f"  Temps CPU      : {cpu_time:.6f} secondes")
print("=" * 55)
