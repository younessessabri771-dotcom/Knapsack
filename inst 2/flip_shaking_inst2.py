import time, re, random

# ─── Chargement Instance 2 depuis data_knapsack.txt ──────────────────────────
with open('data_knapsack.txt', 'r') as f:
    content = f.read()
block = content.split('n=')[2]
W     = int(re.search(r'W=(\d+);', block).group(1))
u     = [int(x) for x in re.search(r'u=\[(.*?)\];', block, re.DOTALL).group(1).split()]
w     = [int(x) for x in re.search(r'w=\[(.*?)\];', block, re.DOTALL).group(1).split()]
n     = len(u)
random.seed(42)

# ─── Fonctions utilitaires ────────────────────────────────────────────────────
def f(x):      return sum(u[i] * x[i] for i in range(n))
def poids(x):  return sum(w[i] * x[i] for i in range(n))

def solution_initiale():
    indices = sorted(range(n), key=lambda i: u[i] / w[i], reverse=True)
    x, p = [0] * n, 0
    for i in indices:
        if p + w[i] <= W:
            x[i] = 1
            p += w[i]
    return x

# ─── 1-Flip Shaking (Algorithme 11) ───────────────────────────────────────────
def flip_shaking(x, r):
    xp = x[:]
    for _ in range(r):
        i   = random.randint(0, n - 1)
        xpp = xp[:]
        xpp[i] = 1 - xpp[i]
        if poids(xpp) <= W:
            xp = xpp
    return xp

# ─── Exécution (démonstration avec r=5 flips) ────────────────────────────────
r  = 5
x0 = solution_initiale()
print(f"Instance 2 chargee : n={n}, W={W}")
print(f"Solution initiale  : profit = {f(x0)}, poids = {poids(x0)}")

start = time.time()
x_shaken = flip_shaking(x0, r)
cpu_time = time.time() - start

print("=" * 57)
print(f"  1-Flip Shaking (r={r} flips) — Instance 2")
print("=" * 57)
print(f"  Profit avant shaking : {f(x0)}")
print(f"  Profit apres shaking : {f(x_shaken)}")
print(f"  Poids total          : {poids(x_shaken)} / {W}")
print(f"  Objets choisis       : {sum(x_shaken)} / {n}")
print(f"  Temps CPU            : {cpu_time:.6f} secondes")
print("=" * 57)
