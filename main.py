import json, math, os, statistics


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


def rank(g, dr):
    dv = g["daily_visits"]
    h = min(g["days_since_release"], 14)
    act = dv[-h:]
    jump = max([act[t] / act[t - 1] for t in range(1, len(act)) if act[t - 1] > 0] or [1])
    la = h <= 4
    if jump >= 3 and not la:
        return -99.0
    nl = 1 - la
    L = sum(act[-3:]) / len(act[-3:])
    lg = [math.log(v + 1) for v in act]
    n = len(lg)
    g7 = slope(lg[-7:]) if n >= 3 else 0.0
    g14 = slope(lg) if n >= 3 else 0.0
    end = sum(lg) / n + g14 * (n - 1) / 2 if n >= 3 else math.log(L + 1)
    ln = math.log(100000 - g["visits"])
    x1 = math.log(max(L, 1)) - ln
    x2 = end - ln
    c7 = max(-0.3, min(0.6, g7)) * nl
    c14 = max(-0.3, min(0.6, g14)) * nl
    lf = math.log(max(g["favorites"] / max(1, g["visits"]), 1e-3))
    ls = math.log(max(g["avg_session_min"], 0.5))
    return (-5.8 * x1 + 7.3 * x2 + 21 * c7 + 14 * c14 + 0.56 * lf + 0.61 * ls + 2 * la
            - 0.44 * la * x1 + 4 * dr * la + 2 * x1 * c7 + 3.1 * h / 14 * nl)


def answer(snap):
    games = snap["games"]
    dr = drift(games)
    if dr < -0.115:
        return []
    k = 10 if dr > 0.1 else 2 if dr < -0.01 else 6
    el = [g for g in games if g["visits"] < 25000]
    zs = sorted(((-rank(g, dr), i) for i, g in enumerate(el)))
    return [el[i]["id"] for _, i in zs[:k]]


for f in sorted(os.listdir("/input")):
    if f.endswith(".in"):
        with open("/input/" + f, encoding="utf-8") as fh:
            snap = json.load(fh)
        with open("/output/" + f[:-3] + ".out", "w") as fh:
            json.dump(answer(snap), fh)
