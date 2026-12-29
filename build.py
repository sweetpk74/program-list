import json, html, collections, pathlib
d = pathlib.Path(__file__).parent
programs = json.loads((d/'data.json').read_text())
assert len(programs)>=160, len(programs)
assert [p['id'] for p in programs]==list(range(1,len(programs)+1))
counts = collections.Counter(p['status'] for p in programs)
groups = [
 ('done','✅ Ho gaya','#22c55e'),
 ('running','Chal raha hai','#38bdf8'),
 ('pending','Pending working','#facc15'),
 ('not_doing','❌ Nahi kar rahe','#f87171'),
 ('closed','Band','#94a3b8'),
]
sections=[]
for status,title,color in groups:
    items=[p for p in programs if p['status']==status]
    rows=[]
    for p in items:
        date = f'<div class="date">📅 {html.escape(p["dateLabel"])}</div>' if p.get('dateLabel') else ''
        note = f'<div class="note">{html.escape(p["note"])}</div>' if p.get('note') else ''
        rows.append(f'<div class="row" data-search="{html.escape((str(p["id"])+" "+p["name"]+" "+(p.get("dateLabel") or "")+" "+(p.get("note") or "")).lower())}"><div class="num">{p["id"]}.</div><div class="body"><div class="name">{html.escape(p["name"])}</div>{date}{note}</div></div>')
    sections.append(f'<section><h2 style="color:{color}">{title} ({len(items)})</h2><div class="card">{"".join(rows)}</div></section>')
page=f'''<!DOCTYPE html>
<html lang="ur"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Program List — {len(programs)} programme</title>
<style>
*{{box-sizing:border-box}} body{{margin:0;background:#0b1220;color:#e5edf7;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;padding:16px 12px 40px}}
.wrap{{max-width:760px;margin:0 auto}} h1{{font-size:26px;margin:4px 0 4px}} .sub{{color:#9fb3c8;margin-bottom:14px}}
input{{width:100%;padding:14px 16px;font-size:17px;border-radius:12px;border:1px solid #2b3b52;background:#111c2e;color:#fff;margin-bottom:18px}}
h2{{font-size:21px;margin:24px 0 10px}} .card{{background:#111c2e;border:1px solid #22334d;border-radius:14px;overflow:hidden}}
.row{{display:flex;gap:10px;padding:13px 14px;border-bottom:1px solid #1d2c44}} .row:last-child{{border-bottom:0}}
.num{{color:#7dd3fc;font-weight:700;min-width:36px}} .name{{font-size:17px;font-weight:650;line-height:1.35}}
.date{{display:inline-block;margin-top:7px;padding:6px 10px;border-radius:999px;background:#facc15;color:#111827;font-size:16px;font-weight:800}}
.note{{color:#a9bccd;font-size:14px;margin-top:6px;line-height:1.45}} .hidden{{display:none}}
</style></head><body><div class="wrap">
<h1>Program List</h1><div class="sub">Kul {len(programs)} programme — submit aur pending par 📅 date naam ke neechay hai. Update: 29 Dec 2026</div>
<input id="q" type="search" placeholder="Search karo — naam ya date, masalan Fly.io ya 16 Jan 2027" oninput="filterRows()">
{''.join(sections)}
</div><script>
function filterRows(){{const q=document.getElementById('q').value.toLowerCase().trim();
document.querySelectorAll('.row').forEach(r=>r.classList.toggle('hidden',!!q&&!r.dataset.search.includes(q)));
document.querySelectorAll('section').forEach(s=>{{const any=[...s.querySelectorAll('.row')].some(r=>!r.classList.contains('hidden'));s.classList.toggle('hidden',!any);}});}}
</script></body></html>'''
(d/'index.html').write_text(page)
print('total',len(programs),dict(counts))
print('Fly.io date in page:', 'Final submitted: 28 Dec' in page)
print('AWS date in page:', 'Last date: 16 Jan 2027' in page)
