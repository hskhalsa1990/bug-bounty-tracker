#!/usr/bin/env python3
"""Draws the 3D diagrams from programs.json. Needs matplotlib."""
import json, collections, pathlib
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
root = pathlib.Path(__file__).resolve().parent
data = json.loads((root/'programs.json').read_text(encoding='utf-8'))
def bar(key, title, out):
    c = collections.Counter(d[key] for d in data).most_common()
    fig = plt.figure(figsize=(10, 7)); ax = fig.add_subplot(projection='3d')
    ax.bar3d(range(len(c)), [0]*len(c), [0]*len(c), .6, .6, [v for _, v in c],
             color=plt.cm.viridis([i/len(c) for i in range(len(c))]))
    for i, (_, v) in enumerate(c): ax.text(i+.3, .3, v + 25, str(v), ha='center')
    ax.set_xticks([i+.3 for i in range(len(c))], [k for k, _ in c], rotation=45, ha='right', fontsize=8)
    ax.set_yticks([]); ax.set_ylim(-.3, .9); ax.set_box_aspect((3, .8, 1.6)); ax.set_title(title); ax.view_init(20, -75)
    fig.subplots_adjust(bottom=.2); fig.savefig(root/out, dpi=110); plt.close(fig)
bar('section', 'Entries by section', 'diagram-sections-3d.png')
bar('type', 'Entries by platform type', 'diagram-types-3d.png')
