"""Undervisited Radar: rank the games likeliest to pass 100,000 visits.

For each snapshot /input/<id>.in the program writes /output/<id>.out, a JSON
list of at most 10 eligible game ids, the likeliest breakout first.

Model: a linear (logistic) score fitted on simulated weeks; a lower score
means a likelier breakout. The week's platform drift decides how many of the
ranked games to list.
"""
import json
import math
import os
import statistics

LOG = math.log


def drift(games):
    """Median of log(last 7 days / first 7 days) over games older than 30 days."""
    ratios = []
    for game in games:
        days = game['daily_visits']
        first, last = sum(days[:7]), sum(days[7:])
        if game['days_since_release'] > 30 and first and last:
            ratios.append(LOG(last / first))
    return statistics.median(ratios) if ratios else 0


def fit(values):
    """Least-squares line through values placed on days 1-n..0.

    Returns (slope per day, fitted value on the last day)."""
    n = len(values)
    return statistics.linear_regression(range(1 - n, 1), values)


def score(game, r):
    """Breakout score of one game (lower is likelier), or None when the game
    is not eligible or had a one-day spike after its launch days."""
    visits = game['visits']
    age = game['days_since_release']
    days = game['daily_visits'][-age:]  # days since release, at most 14
    n = len(days)
    if visits >= 25000:
        return None
    launch = age < 5
    if not launch and any(a >= 1 and b >= 3 * a for a, b in zip(days, days[1:])):
        return None
    logs = [LOG(x + 1) for x in days]
    recent = statistics.mean(days[-3:])
    level = LOG(max(recent, 1))  # log level of the last 3 days
    need = LOG(1e5 - visits)  # log of the visits still needed
    if n > 2:
        slope, end = fit(logs)
    else:
        slope, end = 0, LOG(recent + 1)
    stay = LOG(max(game['favorites'] / max(1, visits) * game['avg_session_min'], 1e-4))
    s = 5.7 * (level + need) - 7.2 * end - 0.59 * stay
    if launch:
        s -= 1.3 - 0.51 * (level - need) + 4.3 * r
    else:
        s -= 9.3 * fit(logs[-7:])[0] + 15 * slope + 0.16 * n
    return s


def picks(r, ranked):
    """How many of the ranked candidates to list, from the week's drift r."""
    if r <= -0.1:  # nothing breaks out
        return 0
    if r < 0:  # quiet week (2 to 4 breakouts): a third pick when unsure
        unsure = len(ranked) > 2 and (ranked[2][0] < 50 or ranked[1][0] < ranked[0][0] + 0.6)
        return 2 + unsure
    if r <= 0.1:  # normal week (4 to 8 breakouts)
        return 6
    return 10  # viral week (more than 10 breakouts)


def answer(snapshot):
    games = snapshot['games']
    r = drift(games)
    ranked = sorted((s, g['id']) for g in games if (s := score(g, r)) is not None)
    return [i for _, i in ranked[:picks(r, ranked)]]


for name in os.listdir('/input/'):
    with open('/input/' + name, encoding='utf-8') as f:
        snapshot = json.load(f)
    with open('/output/' + name[:-3] + '.out', 'w') as f:
        json.dump(answer(snapshot), f)
