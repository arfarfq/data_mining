"""Insert saved Group17_Clustering_Code notebook results into the report.

No cells are executed. PNGs are copied byte for byte; tables retain saved strings.
Run from any directory with Python 3. No third-party dependencies are required.
"""
import base64
import hashlib
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / 'report'
NOTEBOOK = ROOT / 'notebooks/Group17_Clustering_Code.ipynb'
DEST = REPORT / 'NotebookOutputs'
FIGURES = REPORT / 'Graphics' / 'notebook_outputs'
DEST.mkdir(exist_ok=True)
FIGURES.mkdir(exist_ok=True)
previous_manifest = json.loads((DEST / 'manifest.json').read_text()) if (DEST / 'manifest.json').exists() else {'outputs': []}
notebook = json.loads(NOTEBOOK.read_text())
manifest = {'notebook': str(NOTEBOOK.relative_to(ROOT)),
            'notebook_sha256': hashlib.sha256(NOTEBOOK.read_bytes()).hexdigest(),
            'outputs': []}

class TableParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.headers, self.rows = [], []
        self.in_head = False
        self.row, self.cell = [], None

    def handle_starttag(self, tag, attrs):
        if tag == 'thead': self.in_head = True
        if tag == 'tr': self.row = []
        if tag in ('td', 'th'): self.cell = ''

    def handle_data(self, data):
        if self.cell is not None: self.cell += data

    def handle_endtag(self, tag):
        if tag in ('td', 'th') and self.cell is not None:
            self.row.append(self.cell.strip())
            self.cell = None
        if tag == 'tr':
            (self.headers if self.in_head else self.rows).append(self.row)
        if tag == 'thead': self.in_head = False

ESCAPES = {'\\': r'\textbackslash{}', '&': r'\&', '%': r'\%', '$': r'\$',
           '#': r'\#', '_': r'\_\allowbreak{}', '{': r'\{', '}': r'\}',
           '~': r'\textasciitilde{}', '^': r'\textasciicircum{}',
           '²': r'\textsuperscript{2}', '×': r'\ensuremath{\times}',
           'χ': r'\ensuremath{\chi}', '−': r'\ensuremath{-}',
           '<': r'\textless{}', '>': r'\textgreater{}', '±': r'\ensuremath{\pm}'}
def tex(text):
    return ''.join(ESCAPES.get(c, c) for c in text)

def table(cell_id, output_id, caption, keep=None, group_by=None):
    data = notebook['cells'][cell_id]['outputs'][output_id]['data']
    parser = TableParser()
    parser.feed(''.join(data['text/html']))
    headers = parser.headers[0].copy()
    if len(parser.headers) > 1:
        headers[0] = parser.headers[1][0]
    if not headers[0]: headers[0] = 'Feature' if not parser.rows[0][0].isdigit() else 'Row'
    rows = parser.rows
    # Default integer DataFrame indices do not convey report information.
    if headers[0] == 'Row':
        headers, rows = headers[1:], [r[1:] for r in rows]
    if keep:
        positions = [headers.index(c) for c in keep]
        headers, rows = keep, [[r[p] for p in positions] for r in rows]
    groups = [(None, rows)]
    if group_by:
        p = headers.index(group_by)
        groups = [(v, [r for r in rows if r[p] == v]) for v in dict.fromkeys(r[p] for r in rows)]
        headers = headers[:p] + headers[p+1:]
        groups = [(v, [r[:p]+r[p+1:] for r in rs]) for v,rs in groups]
    result = []
    for group, group_rows in groups:
        # Repeat the identifier in each block of at most five measurements.
        for start in range(1, len(headers), 5):
            indices = [0] + list(range(start, min(start + 5, len(headers))))
            hh = [headers[p] for p in indices]
            rr = [[r[p] for p in indices] for r in group_rows]
            title = caption + (f' ({group})' if group else '')
            if len(headers) > 6:
                title += f' -- block {(start-1)//5+1}'
            # Text labels get more width; all saved strings remain unedited.
            longest = [max(len(r[p]) for r in [hh]+rr) for p in range(len(hh))]
            weights = [2.4 if (p == 0 and longest[p] > 15) else 1.0 for p in range(len(hh))]
            total = sum(weights)
            if len(rr) <= 12:
                result.append(r'\Needspace{' + str((len(rr) + 5) * 12 + 24) + 'pt}')
            result += [r'\begingroup', r'\fontsize{8.5}{10.5}\selectfont', r'\setlength{\tabcolsep}{3pt}',
                       r'\setlength{\emergencystretch}{1em}', r'\renewcommand{\arraystretch}{1.12}',
                       r'\begin{longtable}{@{}' + ''.join('p{'+f'{(w/total):.5f}'+r'\dimexpr\linewidth-'+str(6*(len(hh)-1))+r'pt\relax}' for w in weights) + '@{}}',
                       r'\caption{' + tex(title) + r'}\label{tab:nb-' + f'{cell_id}-{output_id}-{group or "all"}-{start}' + r'}\\',
                       r'\toprule', ' & '.join(r'\textbf{' + tex(h) + '}' for h in hh) + r' \\', r'\midrule',
                       r'\endfirsthead', r'\multicolumn{' + str(len(hh)) + r'}{l}{\small ' + tex(title) + r' (continued)}\\',
                       r'\toprule', ' & '.join(r'\textbf{' + tex(h) + '}' for h in hh) + r' \\', r'\midrule',
                       r'\endhead', r'\bottomrule', r'\endfoot']
            result += [' & '.join(tex(v) for v in r) + r' \\' for r in rr]
            result += [r'\end{longtable}', r'\endgroup', '']
    manifest['outputs'].append({'cell': cell_id, 'output': output_id, 'type': 'table',
                                'caption': caption, 'columns': keep, 'saved_rows': len(parser.rows)})
    return '\n'.join(result)

def image(cell_id, output_id, caption):
    value = notebook['cells'][cell_id]['outputs'][output_id]['data']['image/png']
    content = base64.b64decode(''.join(value) if isinstance(value, list) else value)
    name = f'cell_{cell_id:02d}_{output_id}.png'
    (FIGURES / name).write_bytes(content)
    manifest['outputs'].append({'cell': cell_id, 'output': output_id, 'type': 'figure',
                               'file': f'Graphics/notebook_outputs/{name}',
                               'sha256': hashlib.sha256(content).hexdigest(), 'caption': caption})
    return '\n'.join([r'\begin{figure}[H]', r'\centering',
                       r'\includegraphics[width=\linewidth,height=.80\textheight,keepaspectratio]{Graphics/notebook_outputs/' + name + '}',
                       r'\caption{' + tex(caption) + '}', r'\label{fig:nb-' + f'{cell_id}-{output_id}' + '}', r'\end{figure}', ''])

def stream(cell_id, output_id):
    value = ''.join(notebook['cells'][cell_id]['outputs'][output_id]['text']).strip()
    manifest['outputs'].append({'cell': cell_id, 'output': output_id, 'type': 'summary'})
    return '\n\n' + tex(value).replace('\n', r'\par ' + '\n') + '\n\n'

# Keep evidence for preparation decisions, model selection, interpretation and
# validation. Omit repeated views, exhaustive score grids and peripheral profiling.
T = {
 13: [(0, 'Missing clustering inputs and baseline fill medians')],
 17: [(0, 'Data preparation summary')],
 21: [(0, 'Median and KNN imputation: hidden-value reconstruction errors')],
 32: [(1, 'Behaviour: marginal gains from an additional cluster', ['k','SSE reduction (%)','R2 gain (pp)','silhouette','Silhouette change']),
      (3, 'Value: marginal gains from an additional cluster', ['k','SSE reduction (%)','R2 gain (pp)','silhouette','Silhouette change'])],
 37: [(1, 'Behaviour: stability across 20 samples', ['method','k','mean_ARI','std_ARI','min_ARI','max_ARI']),
      (3, 'Value: stability across 20 samples', ['method','k','mean_ARI','std_ARI','min_ARI','max_ARI'])],
 44: [(1, 'Behaviour cluster sizes'), (3, 'Value cluster sizes')],
 47: [(1, 'Behaviour clusters: observed mean profiles', ['Behavior_Cluster','avg_weekly_visits','meeting_room_hours','event_space_hours','guest_passes_issued']),
      (3, 'Behaviour clusters: observed median profiles', ['Behavior_Cluster','avg_weekly_visits','meeting_room_hours','event_space_hours','guest_passes_issued'])],
 48: [(1, 'Value clusters: observed mean profiles'), (3, 'Value clusters: observed median profiles')],
 59: [(0, 'Zero-revenue diagnostics by Value cluster', ['Value_Cluster','Members','Zero_Revenue_Pct','Missing_Revenue','Renewed_Pct','Mean_Weekly_Visits'])],
 62: [(1, 'Behaviour and Value: member counts'), (3, 'Value composition within each Behaviour cluster (%)'), (5, 'Behaviour and Value combinations: share of all members (%)')],
 65: [(1, 'Key profiles of the 21 Behaviour and Value combinations', ['Combination','Member_Share_%','Revenue_Share_%','Mean_Renewals','Weekly_Visits'])],
 72: [(1, 'Final segments: financial characteristics', ['Final_Segment','Member_Share_%','Revenue_Share_%','Revenue_Index','Median_Revenue','Mean_Renewals']),
      (3, 'Final segments: behavioural characteristics', ['Final_Segment','Weekly_Visits','Meeting_Hours','Event_Hours','Guest_Passes'])],
}
I = {
 19: [(1, 'Distributions of the observed clustering features')],
 26: [(0, 'SSE, explained variance and silhouette across candidate cluster counts')],
 28: [(0, 'Behaviour: silhouette bands for the saved candidate solutions'), (1, 'Value: silhouette bands for the saved candidate solutions')],
 39: [(0, 'Variation in Adjusted Rand Index across the 20 resamples')],
 50: [(0, 'Standardised mean profiles for the selected Behaviour and Value clusters')],
 57: [(0, 'Member share and recorded revenue share by perspective')],
 70: [(0, 'Mapping the 21 combinations to the seven final business segments')],
 76: [(0, 'Standardised profiles of the seven final segments')],
 81: [(0, 'Adjusted residuals and departures from independence')],
 84: [(2, 'Membership plan mix of the seven final segments')],
}
S = {4:[0]}
blocks = {}
for cell_id in sorted(set(T)|set(I)|set(S)):
    outputs = {}
    for args in T.get(cell_id, []): outputs[args[0]] = table(cell_id, *args)
    for args in I.get(cell_id, []): outputs[args[0]] = image(cell_id, *args)
    for output_id in S.get(cell_id, []): outputs[output_id] = stream(cell_id, output_id)
    path = DEST / f'cell_{cell_id:02d}.tex'
    path.write_text(f'% Saved outputs from notebook cell {cell_id}; do not edit values.\n' + '\n'.join(outputs[j] for j in sorted(outputs)))
    previous_markdown = max(i for i in range(cell_id) if notebook['cells'][i]['cell_type'] == 'markdown')
    blocks.setdefault(previous_markdown, []).append(r'\input{NotebookOutputs/' + path.stem + '}')

inserted = set()
for chapter in (REPORT / 'Chapters').glob('*.tex'):
    content = chapter.read_text()
    if '% Notebook Markdown cell ' not in content: continue
    content = re.sub(r'(?m)^\\input\{NotebookOutputs/cell_\d+\}\n?', '', content)
    chunks = re.split(r'(?=% Notebook Markdown cell \d+\n)', content)
    for k, chunk in enumerate(chunks):
        match = re.match(r'% Notebook Markdown cell (\d+)\n', chunk)
        if match and int(match[1]) in blocks:
            markdown_id = int(match[1])
            chunks[k] = chunk.rstrip() + '\n\n' + '\n'.join(blocks[markdown_id]) + '\n\n'
            inserted.add(markdown_id)
    chapter.write_text(''.join(chunks))
assert inserted == set(blocks), (inserted, set(blocks))
retained_cells = {o['cell'] for o in manifest['outputs']}
retained_figures = {o['file'] for o in manifest['outputs'] if o['type'] == 'figure'}
for output in previous_manifest['outputs']:
    if output['cell'] not in retained_cells:
        (DEST / f"cell_{output['cell']:02d}.tex").unlink(missing_ok=True)
    if output['type'] == 'figure' and output['file'] not in retained_figures:
        (REPORT / output['file']).unlink(missing_ok=True)
(DEST / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
print(f'Inserted {len(manifest["outputs"])} saved outputs from {len(set(T)|set(I)|set(S))} code cells.')
