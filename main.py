import json, math, os, statistics

W = [2.697, 1.088, 21.77, 27.0, 1.215, 0.8504, 4.929, 0.1946, -0.1557, 5.186, 5.76]


def slope(y):
    n = len(y)
    m = (n - 1) / 2
    a = sum(y) / n
    return sum((i - m) * (v - a) for i, v in enumerate(y)) / sum((i - m) ** 2 for i in range(n))


def drift(games):
    xs = []
    for g in games:
        dv = g["daily_visits"]
        a, b = sum(dv[:7]), sum(dv[7:])
        if g["visits"] >= 25000 and g["days_since_release"] > 30 and a > 0 and b > 0:
            xs.append(math.log(b / a))
    return statistics.median(xs) if xs else 0.0


def prob(g, dr):
    dv = g["daily_visits"]
    h = min(g["days_since_release"], 14)
    act = dv[-h:]
    jump = max([act[t] / act[t - 1] for t in range(1, len(act)) if act[t - 1] > 0] or [1])
    la = 1.0 if h <= 4 else 0.0
    if jump >= 3 and not la:
        return 0.0
    nl = 1 - la
    L = sum(act[-3:]) / len(act[-3:])
    lg = [math.log(v + 1) for v in act]
    g7 = slope(lg[-7:]) if len(lg) >= 3 else 0.0
    g14 = slope(lg) if len(lg) >= 3 else 0.0
    g7 = max(-0.3, min(0.6, g7)) * nl
    g14 = max(-0.3, min(0.6, g14)) * nl
    x1 = math.log(max(L, 1)) - math.log(100000 - g["visits"])
    lf = math.log(max(g["favorites"] / max(1, g["visits"]), 1e-3))
    ls = math.log(max(g["avg_session_min"], 0.5))
    x = [1, x1, g7, g14, lf, ls, dr, la, la * x1, dr * la, x1 * g7]
    z = sum(a * b for a, b in zip(W, x))
    return 1 / (1 + math.exp(-max(-30, min(30, z))))


def answer(snap):
    games = snap["games"]
    dr = drift(games)
    if dr < -0.11:
        return []
    k = 10 if dr > 0.1 else 2 if dr < -0.01 else 5
    el = [g for g in games if g["visits"] < 25000]
    ps = sorted(((-prob(g, dr), i, g["id"]) for i, g in enumerate(el)))
    return [t[2] for t in ps[:k] if t[0] < 0]


for f in sorted(os.listdir("/input")):
    if f.endswith(".in"):
        with open("/input/" + f, encoding="utf-8") as fh:
            snap = json.load(fh)
        with open("/output/" + f[:-3] + ".out", "w") as fh:
            json.dump(answer(snap), fh)
