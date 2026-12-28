#!/usr/bin/env python3
"""Builds graph/catalogue.tsv and the graph files from the lists in this repository.

Run from the repository root:  python3 graph/build.py
It needs graphify (pip install graphifyy) for the graph; the catalogue is written without it."""
import re, sys, json, glob, csv, collections, os
ME = 'Angroys'
LINK = re.compile(r'\[(.+?)\]\((.+?)\)')
def txt(s):
    s = LINK.sub(r'\1', s); return re.sub(r'[`*]', '', s).strip()
def strip_count(h): return re.sub(r'\s*\(\d+\)$', '', h).strip()
def tables(path):
    """Yields (h2, h3/h4, cells) for every table row that starts with a link or a folder."""
    h2 = h3 = None
    for l in open(path, encoding='utf-8'):
        l = l.rstrip('\n')
        if l.startswith('## '): h2, h3 = strip_count(l[3:]), None
        elif l.startswith('### ') or l.startswith('#### '): h3 = strip_count(l.split(' ', 1)[1])
        elif l.startswith('| ') and not l.startswith('| ---'):
            c = [x.strip() for x in l.strip('|').split('|')]
            if c and LINK.search(c[0]): yield h2, h3, c
rows = []
def add(name, area, by, topic, group, url, folder, what, licence='', original=''):
    rows.append(dict(name=name, area=area, by=by, topic=topic or '', group=group or '', url=url, folder=folder,
                     what=txt(what), licence=txt(licence), original=txt(original)))
def ours(link):
    n = LINK.search(link).group(1); return n, f'https://github.com/{ME}/{n}'
# apps built here: "### [name](..)" under "## Topic", description is the next paragraph
h2 = None; lines = open('apps/README.md', encoding='utf-8').read().split('\n')
for i, l in enumerate(lines):
    if l.startswith('## '): h2 = l[3:]
    if h2 in ('Results', 'Built by other people'): break
    if l.startswith('### ['):
        n, u = ours(l); j = i + 1
        while not lines[j].strip(): j += 1
        para = []
        while lines[j].strip() and not lines[j].startswith('- '): para.append(lines[j].strip()); j += 1
        what = ' '.join(para); o = re.search(r'\[([^\]]+)\]\(https', what)
        add(n, 'apps', 'Mac on Blood', h2, '', u, 'apps/' + n, what.split('. ')[0].rstrip('.'), '', o.group(1) if o else '')
for h2, h3, c in tables('apps/README.md'):
    if h2 == 'Built by other people' and len(c) >= 4:
        m = LINK.search(c[0]); f = c[1].strip('`')
        add(m.group(1), 'apps', 'other', re.sub(r':.*', '', h3), h3, m.group(2), 'apps/' + f if 'link only' not in f else '', c[2], c[3])
for h2, h3, c in tables('libraries/README.md'):
    if h2 == 'Ready to install':
        n, u = ours(c[0]); add(n, 'libraries', 'Mac on Blood', 'Ready to install', '', u, 'libraries/' + n, c[2], '', c[1])
    elif h2 == 'Prototypes' and h3:
        m = LINK.search(c[0]); add(m.group(1), 'libraries', 'Mac on Blood', 'Prototypes', h3, m.group(2), '', c[1] + ' (prototype, no repository yet)', '', m.group(1))
    elif h2 == 'Built by other people' and len(c) >= 4:
        m = LINK.search(c[0]); add(m.group(1), 'libraries', 'other', 'Libraries by other people', h3, m.group(2), 'libraries/' + c[1].strip('`'), c[2], c[3])
for p in sorted(glob.glob('libraries/topics/*.md')):
    title = open(p, encoding='utf-8').readline()[2:].split(':')[0].strip()
    for h2, h3, c in tables(p):
        n, u = ours(c[0]); add(n, 'libraries', 'Mac on Blood', 'Ports with code', title, u, 'libraries/' + n, c[1], '', n.replace('-port-blood', '').replace('-blood', ''))
topic_files = {}
ecosystem_urls = set()
for p in sorted(glob.glob('ecosystem/topics/*/README.md')):
    title = strip_count(open(p, encoding='utf-8').readline()[2:].strip())
    topic_files[title] = p
    for h2, h3, c in tables(p):
        m = LINK.search(c[0])
        if m.group(2).lower() in ecosystem_urls:
            raise ValueError('Duplicate ecosystem repository: ' + m.group(1))
        ecosystem_urls.add(m.group(2).lower())
        folder = '' if c[1].startswith('link only') else 'ecosystem/' + c[1].strip('`')
        add(m.group(1), 'ecosystem', 'other', title, h2, m.group(2), folder, c[2], c[5])
if not ecosystem_urls:
    raise ValueError('No ecosystem projects found in the topic pages')

# The app and library overviews omit some narrower catalogue groups.
if os.path.isfile('graph/catalogue.tsv'):
    def key(r): return r['area'], r['topic'], r['url']
    with open('graph/catalogue.tsv', encoding='utf-8', newline='') as f:
        groups = {key(r): r['group'] for r in csv.DictReader(f, delimiter='\t') if r['group']}
    for r in rows:
        if r['area'] != 'ecosystem' and r['by'] == 'other' and (not r['group'] or r['group'] == r['topic']):
            r['group'] = groups.get(key(r), r['group'])

cols = ['name', 'area', 'by', 'topic', 'group', 'what', 'licence', 'original', 'folder', 'url']
with open('graph/catalogue.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n'); w.writerow(cols)
    for r in rows: w.writerow([r[c].replace('\t', ' ') for c in cols])
print(f'catalogue: {len(rows)} projects', dict(collections.Counter(r['area'] for r in rows)))

# ---- graph ----
def nid(kind, s): return kind + '_' + re.sub(r'[^a-z0-9]+', '_', s.lower()).strip('_')
nodes = {}; edges = []
def node(i, label, src, **kw):
    nodes.setdefault(i, dict(id=i, label=label, file_type='concept', source_file=src, **kw)); return i
def edge(a, b, rel, src): edges.append(dict(source=a, target=b, relation=rel, confidence='EXTRACTED', source_file=src, weight=1.0))
SRC = {'apps': 'apps/README.md', 'libraries': 'libraries/README.md', 'ecosystem': 'ecosystem/README.md'}
root = node('mac_on_blood', 'Mac on Blood', 'README.md', kind='root')
owners = collections.Counter(r['name'].split('/')[0] for r in rows if '/' in r['name'])
for r in rows:
    src = topic_files[r['topic']] if r['area'] == 'ecosystem' else SRC[r['area']]
    a = node(nid('area', r['area']), {'apps': 'Apps', 'libraries': 'Libraries', 'ecosystem': 'Ecosystem'}[r['area']], src, kind='area')
    t = node(nid('topic', r['area'] + ' ' + r['topic']), f"{r['topic']} ({r['area']})", src, kind='topic')
    if (a, root) not in {(e['source'], e['target']) for e in edges}: edge(a, root, 'part_of', 'README.md')
    if (t, a) not in {(e['source'], e['target']) for e in edges}: edge(t, a, 'part_of', src)
    parent = t
    if r['group']:
        g = node(nid('group', r['area'] + ' ' + r['topic'] + ' ' + r['group']), f"{r['group']} ({r['topic']})", src, kind='group')
        if (g, t) not in {(e['source'], e['target']) for e in edges}: edge(g, t, 'part_of', src)
        parent = g
    p = node(nid('repo', r['area'] + ' ' + r['name']), (r['name'] + ': ' + r['what'])[:140], src, kind='project', name=r['name'], what=r['what'], url=r['url'], folder=r['folder'], licence=r['licence'], by=r['by'])
    edge(p, parent, 'listed_in', src)
    if r['by'] == 'Mac on Blood':
        edge(p, node('by_mac_on_blood', 'Built by Mac on Blood', 'README.md', kind='maker'), 'built_by', src)
        if r['original'] and r['original'].lower() != r['name'].lower():
            edge(p, node(nid('orig', r['original']), r['original'] + ' (original)', src, kind='original'), 'port_of', src)
    elif '/' in r['name'] and owners[r['name'].split('/')[0]] >= 3:
        o = r['name'].split('/')[0]; edge(p, node(nid('owner', o), o + ' (GitHub account)', src, kind='maker'), 'built_by', src)
    m = re.search(r'(?:port|rewrite|clone|replacement) (?:of|for) (?:the )?([A-Z][\w.+-]+|[a-z][\w.+-]*[-_.0-9][\w.+-]*)', r['what']) if r['by'] == 'other' else None
    if m: edge(p, node(nid('orig', m.group(1)), m.group(1) + ' (original)', src, kind='original'), 'port_of', src)
ext = dict(nodes=list(nodes.values()), edges=edges, hyperedges=[], input_tokens=0, output_tokens=0)
try:
    from graphify.build import build_from_json
    from graphify.cluster import cluster
    from graphify.export import to_json, to_html
except ImportError:
    json.dump(ext, open('graph/extraction.json', 'w')); sys.exit('graphify is not installed: wrote graph/extraction.json only')
G = build_from_json(ext, root='.', directed=False)
comm = cluster(G)
labels = {}
for cid, members in comm.items():
    tops = [G.nodes[m]['label'] for m in members if G.nodes[m].get('kind') in ('topic', 'group', 'area', 'root')]
    tops.sort(key=lambda s: ('(' in s, len(s)))
    labels[cid] = re.sub(r'\s*\(.*\)$', '', tops[0]) if tops else G.nodes[max(members, key=G.degree)]['label']
to_json(G, comm, 'graph/graph.json', force=True, community_labels=labels)
json.dump({str(k): v for k, v in labels.items()}, open('graph/labels.json', 'w'), indent=1, sort_keys=True)
to_html(G, comm, 'docs/graph.html', community_labels=labels)
print(f'graph: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges, {len(comm)} communities')
