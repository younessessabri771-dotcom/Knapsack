import time

# ─── Instance 1 ───────────────────────────────────────────────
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

# ─── Greedy 5 : Destructive Reverse ───────────────────────────
def greedy_destructive_reverse(u, w, W, n):
    # Trier les indices par densité (u/w) CROISSANTE (les moins denses d'abord)
    indices = sorted(range(n), key=lambda i: u[i] / w[i])

    # Commencer avec tous les objets dans le sac
    x = [1] * n
    poids_total = sum(w)
    profit_total = sum(u)

    # Retirer les objets les moins denses jusqu'à respecter la capacité
    for i in indices:
        if poids_total <= W:
            break  # Contrainte respectée, on s'arrête
        x[i] = 0
        poids_total -= w[i]
        profit_total -= u[i]

    return x, profit_total, poids_total

# ─── Exécution et affichage ────────────────────────────────────
start = time.time()
x, profit, poids = greedy_destructive_reverse(u, w, W, n)
cpu_time = time.time() - start

print("=" * 50)
print("  Greedy 5 : Destructive Reverse — Instance 1")
print("=" * 50)
print(f"  Profit total   : {profit}")
print(f"  Poids total    : {poids} / {W}")
print(f"  Objets choisis : {sum(x)} / {n}")
print(f"  Temps CPU      : {cpu_time:.6f} secondes")
print("=" * 50)
