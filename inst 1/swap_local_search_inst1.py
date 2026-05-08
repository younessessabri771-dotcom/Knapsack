import time

# ─── Instance 1 ───────────────────────────────────────────────────────────────
n = 100
W = 1400
u = [4,7,8,2,1,1,9,5,5,3,9,9,5,4,4,9,3,7,9,7,10,9,1,9,5,3,2,6,2,2,
     3,10,4,2,4,5,9,2,5,8,5,2,9,6,1,8,10,6,1,8,6,4,8,8,8,1,8,9,9,3,
     5,6,3,7,6,8,8,3,4,3,10,4,6,4,2,2,6,10,10,8,3,7,7,10,8,7,1,1,4,8,
     5,6,3,9,8,7,6,5,5,1]
w = [18,16,18,11,13,17,10,19,14,17,19,12,17,10,20,16,15,16,10,20,11,20,
     14,16,19,13,16,19,16,12,17,11,16,17,12,12,19,13,18,14,14,16,11,10,
     10,19,12,13,20,20,19,12,12,18,17,20,15,16,18,10,15,19,12,16,12,15,
     11,12,20,20,15,18,15,13,19,15,15,11,18,11,15,18,10,18,19,12,16,17,
     16,17,12,12,14,15,15,15,12,16,16,12]

# ─── Fonctions utilitaires ────────────────────────────────────────────────────
def f(x):
    return sum(u[i] * x[i] for i in range(n))

def poids(x):
    return sum(w[i] * x[i] for i in range(n))

def solution_initiale():
    """Greedy Max Density comme solution de départ"""
    indices = sorted(range(n), key=lambda i: u[i] / w[i], reverse=True)
    x = [0] * n
    p = 0
    for i in indices:
        if p + w[i] <= W:
            x[i] = 1
            p += w[i]
    return x

# ─── Swap Local Search (First-Improvement) ────────────────────────────────────
# Algorithme 6 : échange un objet présent contre un objet absent
# Stratégie First-Improvement : on accepte la 1ère amélioration trouvée
def swap_local_search(x):
    x = x[:]
    improvement = True
    while improvement:
        improvement = False
        for i in range(n - 1):
            for j in range(i + 1, n):
                if x[i] != x[j]:           # l'un est dedans, l'autre dehors
                    xp = x[:]
                    xp[i], xp[j] = xp[j], xp[i]   # échange
                    if poids(xp) <= W and f(xp) > f(x):
                        x = xp
                        improvement = True
                        break               # sortie boucle j
            if improvement:
                break                       # sortie boucle i → recommencer repeat
    return x

# ─── Exécution ────────────────────────────────────────────────────────────────
x0 = solution_initiale()
print(f"Solution initiale : profit = {f(x0)}, poids = {poids(x0)}")

start = time.time()
x_swap = swap_local_search(x0)
cpu_time = time.time() - start

print("=" * 57)
print("  Swap Local Search (First-Improvement) — Instance 1")
print("=" * 57)
print(f"  Profit total   : {f(x_swap)}")
print(f"  Poids total    : {poids(x_swap)} / {W}")
print(f"  Objets choisis : {sum(x_swap)} / {n}")
print(f"  Temps CPU      : {cpu_time:.6f} secondes")
print("=" * 57)
