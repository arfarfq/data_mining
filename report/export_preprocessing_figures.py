"""Reproduce preparation only and export report evidence; no clustering is fitted."""
import base64
import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
os.environ.setdefault('MPLCONFIGDIR', '/tmp/acdc-preprocessing-matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
NB = ROOT / 'notebooks/Group17_Clustering_Code.ipynb'
DEST = ROOT / 'report/Graphics/analysis'
notebook = json.loads(NB.read_text())
ns = {}
os.chdir(ROOT)
for cell in notebook['cells']:
    if cell['cell_type'] != 'code':
        continue
    source = ''.join(cell['source'])
    if source.startswith('# Calculate quartiles'):
        evidence_cell = cell
        break
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(source, '<notebook preparation>', 'exec'), ns)
    ns['display'] = lambda *args, **kwargs: None
observed = ns['model_observed']
plt.rcParams.update({'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False})
labels = ['Weekly visits', 'Meeting hours', 'Event hours', 'Guest passes', 'Lifetime revenue', 'Renewals']
fig, ax = plt.subplots(figsize=(7, 2.8), layout='constrained')
rates = observed.isna().mean().to_numpy() * 100
ax.barh(labels[::-1], rates[::-1], color='#087F6D')
for i, v in enumerate(rates[::-1]):
    ax.text(v + .13, i, f'{v:.2f}%', va='center', fontsize=9)
ax.set(xlabel='Missing cells (% of 15,448 eligible members)', xlim=(0, 10.1))
fig.savefig(DEST / 'preparation_missingness.pdf', bbox_inches='tight')
plt.close(fig)
images = [o['data']['image/png'] for o in evidence_cell['outputs'] if 'image/png' in o.get('data', {})]
(DEST / 'preparation_distributions.png').write_bytes(base64.b64decode(images[0]))
validation = pd.read_csv(ROOT / 'outputs/deliverable2/imputation_validation.csv')
fig, ax = plt.subplots(figsize=(7, 2.8), layout='constrained')
names = ['Meeting hours', 'Event hours', 'Guest passes', 'Lifetime revenue', 'Renewals']
for offset, method, color in [(-.18, 'Median', '#087F6D'), (.18, 'KNN', '#C18A43')]:
    vals = validation.loc[validation.method.eq(method), 'log MAE'].to_numpy()
    ax.bar([i + offset for i in range(5)], vals, width=.34, label=method, color=color)
ax.set(xticks=range(5), xticklabels=names, ylabel='Mean absolute error in log(1 + value)')
ax.legend(frameon=False)
fig.savefig(DEST / 'preparation_imputation.pdf', bbox_inches='tight')
plt.close(fig)
manifest = {
    'notebook': str(NB.relative_to(ROOT)),
    'notebook_sha256': hashlib.sha256(NB.read_bytes()).hexdigest(),
    'figures': {
        'preparation_missingness.pdf': 'Section 6: deterministic preparation replay, eligible observed inputs',
        'preparation_distributions.png': 'Section 9: unaltered embedded distribution graph',
        'preparation_imputation.pdf': 'Section 9: saved imputation_validation.csv; log MAE',
    },
    'preparation_summary': {'source': len(ns['raw']), 'deduplicated': len(ns['source_members']),
                            'eligible': len(observed), 'any_imputed': int(observed.isna().any(axis=1).sum())},
}
(DEST / 'preparation_manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
print(json.dumps(manifest['preparation_summary']))
