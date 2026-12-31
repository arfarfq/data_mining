"""Export saved notebook evidence for sections after Profiling and integration.

Run with Python 3; no notebook cells are executed. Existing earlier exports are
left untouched. Cell and output indices below are zero-based.
"""
import base64
import hashlib
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / 'report'
SOURCE = ROOT / 'notebooks/Group17_Clustering_Code.ipynb'
notebook = json.loads(SOURCE.read_bytes())
FIGURES = REPORT / 'Graphics/current_results'
TABLES = REPORT / 'NotebookOutputs'
FIGURES.mkdir(parents=True, exist_ok=True)
manifest = {
    'notebook': str(SOURCE.relative_to(ROOT)),
    'notebook_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    'indexing': 'zero-based cell and output indices',
    'figures': [], 'tables': []
}


class HTMLTable(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows, self.row, self.cell = [], None, None

    def handle_starttag(self, tag, attrs):
        if tag == 'tr':
            self.row = []
        elif tag in ('td', 'th'):
            self.cell = ''

    def handle_data(self, value):
        if self.cell is not None:
            self.cell += value

    def handle_endtag(self, tag):
        if tag in ('td', 'th') and self.cell is not None:
            self.row.append(self.cell.strip())
            self.cell = None
        elif tag == 'tr' and self.row is not None:
            self.rows.append(self.row)
            self.row = None


def rows(cell, output):
    parser = HTMLTable()
    parser.feed(''.join(notebook['cells'][cell]['outputs'][output]['data']['text/html']))
    return parser.rows


def records(cell, output):
    table = rows(cell, output)
    return [dict(zip(table[0], row)) for row in table[1:] if row[0].isdigit()]


def table(caption, label, headers, body, spec, long=False):
    if long:
        start = [r'\begingroup\small', r'\setlength{\tabcolsep}{4pt}',
                 r'\begin{longtable}{' + spec + '}',
                 r'\caption{' + caption + r'}\label{' + label + r'}\\',
                 r'\toprule', ' & '.join(headers) + r' \\', r'\midrule',
                 r'\endfirsthead', r'\toprule', ' & '.join(headers) + r' \\',
                 r'\midrule', r'\endhead', r'\bottomrule\endfoot']
        end = [r'\end{longtable}', r'\endgroup']
    else:
        start = [r'\begin{table}[htbp]', r'\centering\smalltable',
                 r'\setlength{\tabcolsep}{3pt}', r'\caption{' + caption + '}',
                 r'\label{' + label + '}',
                 r'\begin{tabularx}{\linewidth}{' + spec + '}', r'\toprule',
                 ' & '.join(headers) + r' \\', r'\midrule']
        end = [r'\bottomrule', r'\end{tabularx}', r'\end{table}']
    return '\n'.join(start + [' & '.join(row) + r' \\' for row in body] + end) + '\n'


def save(name, content, sources):
    path = TABLES / (name + '.tex')
    path.write_text('% Generated from saved notebook outputs; see current_results_manifest.json.\n' + content)
    manifest['tables'].append({'file': str(path.relative_to(REPORT)), 'sources': sources})


for cell, output, name in [
    (56, 0, 'som_perspective_scores'), (91, 0, 'ward_selection'),
    (91, 1, 'ward_tree'), (99, 2, 'ward_profiles'),
    (87, 0, 'adjusted_residuals'), (95, 1, 'ward_projections'),
    (97, 0, 'ward_silhouette'), (107, 0, 'ward_revenue'),
    (107, 1, 'ward_plans')
]:
    encoded = notebook['cells'][cell]['outputs'][output]['data']['image/png']
    content = base64.b64decode(''.join(encoded))
    path = FIGURES / (name + '.png')
    path.write_bytes(content)
    manifest['figures'].append({
        'file': str(path.relative_to(REPORT)), 'cell': cell, 'output': output,
        'sha256': hashlib.sha256(content).hexdigest()
    })

scores = records(28, 1)
assert len(scores) == 42
selected = [r for r in scores if int(r['k']) == (7 if r['perspective'] == 'Behavior' else 3)]
save('current_selected_models', table(
    'Direct algorithm comparison at the retained perspective counts.',
    'tab:selected-model-comparison',
    ['Perspective', 'Configuration', '$K$', 'SSE', '$R^2$ (\\%)', 'Silhouette'],
    [[r['perspective'].replace('Behavior', 'Behaviour'), r['method'], r['k'],
      f"{float(r['SSE']):,.2f}", f"{100*float(r['R2']):.2f}", r['silhouette']]
     for r in selected], '@{}lYrrrr@{}'), [[28, 1]])

for perspective, name, label in [
    ('Behavior', 'behaviour', 'tab:behaviour-full-comparison'),
    ('Value', 'value', 'tab:value-full-comparison')
]:
    save('current_' + name + '_comparison', table(
        perspective.replace('Behavior', 'Behaviour') + ': direct clustering results for the current 15,393-member run. Shares use all members; silhouette uses the common sample.',
        label, ['$K$', 'Configuration', 'SSE', '$R^2$', 'Silhouette', 'Smallest (\\%)', 'Largest (\\%)'],
        [[r['k'], r['method'], f"{float(r['SSE']):,.4f}", r['R2'], r['silhouette'],
          f"{100*int(r['smallest n'])/15393:.2f}", f"{100*float(r['largest share']):.2f}"]
         for r in scores if r['perspective'] == perspective], '@{}rlrrrrr@{}', long=True), [[28, 1]])

behaviour_names = ['Regular Workspace Users', 'Meeting and Guest Users', 'Multi-Service Power Users',
                   'Meeting Room Specialists', 'Event and Meeting Users', 'Occasional Workspace Users',
                   'Guest-Oriented Users']
value_names = ['Standard-Value, Low-Renewal Members', 'High-Value Repeat Members', 'Near-Zero Recorded Value Members']
br = rows(63, 1)
vr = rows(64, 1)
vm = rows(64, 3)
bdata = [r for r in br[1:] if r[0].isdigit()]
vdata = [r for r in vr[1:] if r[0].isdigit()]
vmed = {r[0]: r for r in vm[1:] if r[0].isdigit()}
save('current_perspective_profiles', table(
    'Mean Behaviour profiles. Visits are weekly; service quantities retain source recording periods.',
    'tab:behaviour-profile-summary', ['ID', 'Profile', 'Members (\\%)', 'Weekly visits', 'Meeting hours', 'Event hours', 'Guest passes'],
    [['B'+r[0], behaviour_names[int(r[0])], *r[2:]] for r in bdata], '@{}lYrrrrr@{}') + '\n' + table(
    'Value profiles. Revenue summaries use observed lifetime revenue in EUR.',
    'tab:value-profile-summary', ['ID', 'Profile', 'Members (\\%)', 'Mean revenue', 'Median revenue', 'Mean renewals'],
    [['V'+r[0], value_names[int(r[0])], r[2], f'{float(r[3]):,.2f}',
      f'{float(vmed[r[0]][3]):,.2f}', r[4]] for r in vdata], '@{}lYrrrr@{}'), [[63, 1], [64, 1], [64, 3]])

names = ['Basic Workspace Users', 'Low-Use Members with Near-Zero Recorded Revenue',
         'Guest and Meeting Users', 'Guest and Meeting Users with Zero Recorded Revenue',
         'Heavy Multi-Service Users', 'Event and Meeting Users with Zero Recorded Revenue',
         'Regular Meeting-Room Users', 'Event and Meeting Users']
quality = {int(r['']): r for r in records(99, 1)}
# The first column is the named index, rather than a blank DataFrame index.
financial_rows = [r for r in rows(103, 26)[1:] if r[0].isdigit()]
assert len(financial_rows) == 8
assert sum(int(r['customers']) for r in quality.values()) == 15393
body = []
for r in financial_rows:
    group = int(r[0]); n = int(quality[group]['customers'])
    body.append(['C'+r[0], names[group], f'{n:,}', f'{100*n/15393:.2f}',
                 r[5], f'{100*int(r[1])/n:.2f}'])
save('current_final_summary', table(
    'Final Ward groups: member and recorded revenue shares. Revenue coverage is the percentage with observed revenue; rounded 0.00 shares need not be exact zero.',
    'tab:final-segment-summary', ['ID', 'Profile', 'Members', 'Member share (\\%)', 'Revenue share (\\%)', 'Revenue coverage (\\%)'],
    body, '@{}lYrrrr@{}'), [[93, 0], [99, 1], [103, 26]])

text = ''.join(notebook['cells'][105]['outputs'][0]['text'])
medians = re.findall(r'Recorded medians: Weekly Visits = ([\d.]+), Meeting Hours = ([\d.]+), Event Hours = ([\d.]+), Guest Passes = ([\d.]+), Lifetime Value = ([\d.]+), Renewals = ([\d.]+)', text)
assert len(medians) == 8
save('current_final_medians', table(
    'Observed medians in original units. Missing values are excluded separately by feature; service quantities retain their source recording periods.',
    'tab:current-final-medians', ['ID', 'Weekly visits', 'Meeting hours', 'Event hours', 'Guest passes', 'Revenue (EUR)', 'Renewals'],
    [['C'+str(i)] + [f'{float(v):,.2f}' for v in values] for i, values in enumerate(medians)],
    '@{}lrrrrrr@{}'), [[105, 0]])

save('current_ward_scores', table(
    'Ward integration evaluated on members in the combined six-feature space. Negative scores refer to the 2,000-member sample.',
    'tab:current-ward-scores', ['$K$', 'SSE', '$R^2$ (\\%)', 'Silhouette', 'Largest (\\%)', 'Negative (\\%)'],
    [[r['k'], f"{float(r['SSE']):,.2f}", f"{100*float(r['R2']):.2f}", r['silhouette'],
      f"{100*float(r['largest share']):.2f}", f"{100*float(r['negative silhouette share']):.2f}"]
     for r in records(89, 2)], '@{}lrrrrr@{}'), [[89, 2]])

(TABLES / 'current_results_manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
print(f'Exported {len(manifest["figures"])} saved figures and {len(manifest["tables"])} table files.')
