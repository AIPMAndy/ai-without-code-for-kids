"""Re-rank nine fictional books, then exhaust a small history space."""
from collections import Counter
import csv, sys
from itertools import product
from pathlib import Path

source = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('samples.csv')
with source.open(encoding='utf-8-sig') as f:
    books = [(int(row['id']), row['kind']) for row in csv.DictReader(f)]

if sorted(n for n, _ in books) != list(range(1,10)) or Counter(k for _,k in books) != {'动物':3,'太空':3,'手工':3}:
    raise ValueError('需要编号 1 到 9，三类各三本。')

def select(history, cap):
    points = dict(zip(('动物', '太空', '手工'), history))
    counts = Counter()
    picks = []
    for idx, kind in sorted(books, key=lambda b: (-points[b[1]], b[0])):
        if counts[kind] < cap:
            counts[kind] += 1
            picks.append(idx)
        if len(picks) == 3:
            break
    assert len(set(picks)) == 3 and max(counts.values()) <= cap
    return picks, len(counts), sum(points[k]*n for k,n in counts.items())

for h in ((3,1,0), (1,1,1)):
    for cap in (3,2,1):
        print(h, '上限', cap, '入选、类别数、总点数', select(h, cap))
change = Counter()
for h in product(range(4), repeat=3):
    _, a, sa = select(h,3)
    _, b, sb = select(h,1)
    change[b-a] += 1
    assert b >= a and sb <= sa
print('类别增量和对应组合数', dict(sorted(change.items())))
