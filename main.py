import difflib, json, os, re

fname = os.listdir('/input')[0]
data = json.load(open('/input/' + fname))
req = data['request']
tok = lambda text: re.findall('[a-z0-9]+', (text or '').lower())
qwords = tok(req['query'])
rscope = set(req['scope'])
limit = req['budget'].get('maxBeliefs', 84)
elig = []
edges = []
hits = []

for ev in data['events']:
  if ev['owner'] == req['user']:
    eid = ev['id']
    attr = ev['attributes']
    escope = set(attr.get('scope', ()))
    univ = 'user:universal' in escope
    scoped = not (escope and rscope) or escope & rscope
    nxt = attr.get('superseded_by')
    active = not (nxt or attr.get('resolved_at') or attr.get('epistemic_status') in ('superseded', 'archived'))
    if nxt:
      edges.append((eid, nxt, 1))
    if active and attr.get('pinned') and (scoped or univ):
      limit -= limit > 0
    elif scoped and not univ and attr.get('type') != 'open_question':
      if active:
        elig.append(eid)
      for pt in attr.get('participants', ()):
        edges.append((eid, pt, 0))
        edges.append((pt, eid, 0))
      phrases = (*attr.get('aliases', ()), attr.get('canonical_name')) if attr else tok(ev['content'].replace('moved', 'live'))
      if any(all(attr and w in qwords or len(w) > 3 and difflib.get_close_matches(w, qwords, 1, .84) for w in tok(p) or ' ') for p in phrases):
        hits.append(eid)

for eid in hits:
  for src, dst, is_sup in edges:
    if src == eid and (is_sup or eid in elig) and dst not in hits:
      hits.append(dst)

out = [eid for eid in hits if eid in elig][:min(limit, req['budget']['top_k'])]
json.dump(out, open('/output/' + fname[:-2] + 'out', 'w'))
