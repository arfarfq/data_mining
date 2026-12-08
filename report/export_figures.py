"""Export notebook figures and reformat its saved results for the LaTeX report.

Run with the project's Python environment from any working directory.
No clustering is rerun. Original embedded figures are retained beside report layouts.
"""
import base64
import contextlib
import hashlib
import io
import json
import os
from pathlib import Path

os.environ.setdefault('MPLCONFIGDIR', '/private/tmp/acdc-report-matplotlib')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'report' / 'Graphics' / 'analysis'
DEST.mkdir(parents=True, exist_ok=True)
NB = ROOT / 'notebooks' / 'Group17_Clustering_Code.ipynb'
notebook = json.loads(NB.read_text())
manifest = {'notebook': str(NB.relative_to(ROOT)),
            'notebook_sha256': hashlib.sha256(NB.read_bytes()).hexdigest(),
            'figures': []}

def images_for(prefix):
    cell = next(c for c in notebook['cells']
                if c['cell_type']=='code' and ''.join(c['source']).startswith(prefix))
    return [base64.b64decode(o['data']['image/png']) for o in cell['outputs']
            if 'image/png' in o.get('data', {})]

for prefix, names in [
    ('fig, axes = plt.subplots(2, 3, figsize=(15, 8)', ['notebook_model_curves.png', 'notebook_full_ward_trees.png']),
    ('membership = pd.DataFrame(selected_labels)', ['notebook_cross_counts.png', 'merge_dendrogram.png']),
    ('selected_specs, selected_labels =', ['notebook_silhouette_bands.png']),
    ('final_profile = profiling_data.loc', ['notebook_profiles.png', 'notebook_context.png', 'notebook_distributions.png'])]:
    for data, name in zip(images_for(prefix), names):
        (DEST / name).write_bytes(data)
        manifest['figures'].append({'file': name, 'source': 'unaltered embedded notebook PNG',
                                   'cell_prefix': prefix, 'sha256': hashlib.sha256(data).hexdigest()})

sns.set_theme(style='whitegrid', context='paper')
plt.rcParams.update({'font.size': 9, 'axes.titlesize': 10, 'axes.labelsize': 9,
                     'xtick.labelsize': 8, 'ytick.labelsize': 8, 'legend.fontsize': 8,
                     'font.family': 'DejaVu Sans', 'pdf.fonttype': 42})

def save(fig, name, source):
    fig.savefig(DEST / f'{name}.pdf', bbox_inches='tight')
    fig.savefig(DEST / f'{name}.png', bbox_inches='tight', dpi=200)
    plt.close(fig)
    manifest['figures'].append({'file': f'{name}.pdf', 'source': source,
                              'note': 'Notebook analysis reformatted for report legibility; unchanged values.'})

scores = pd.read_csv(ROOT / 'outputs/deliverable2/perspective_model_comparison.csv')
fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.8), layout='constrained')
for ax, perspective in zip(axes, ['Behavior', 'Value']):
    second = ax.twinx()
    for method, color, marker in [('K-means++', '#087f6d', 'o'), ('Ward', '#a65b16', 's')]:
        g = scores[scores.perspective.eq(perspective) & scores.method.eq(method)]
        ax.plot(g.k, g.SSE/1000, marker=marker, markersize=3, color=color, label=f'{method}: SSE')
        second.plot(g.k, g.silhouette, marker=marker, markersize=3, linestyle='--', color=color,
                    label=f'{method}: silhouette')
    ax.set(title=perspective.replace('Behavior', 'Behaviour'), xlabel='Number of clusters',
           ylabel='SSE (thousands)', xticks=[2, 4, 6, 8])
    second.set(ylabel='Sampled silhouette', ylim=(.3, .65))
    second.grid(False)
    ax.legend(loc='upper right', frameon=False, fontsize=6)
save(fig, 'model_comparison', 'Notebook Section 10; perspective_model_comparison.csv. Solid=SSE; dashed=silhouette.')

# Replay only deterministic preparation cells, then attach the saved final labels.
# This reproduces the notebook's profile heatmap, not a new model or clustering fit.
namespace = {}
old_cwd = Path.cwd()
try:
    os.chdir(ROOT)
    for cell in notebook['cells']:
        if cell['cell_type']!='code': continue
        source = ''.join(cell['source'])
        if source.startswith('q1, q3 ='): break
        namespace['display'] = lambda *args, **kwargs: None
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(source, '<notebook preparation>', 'exec'), namespace)
finally:
    os.chdir(old_cwd)

assignments = pd.read_csv(ROOT / 'outputs/deliverable2/member_segments.csv').set_index('member_id')
labels = assignments.loc[namespace['model_member_ids'], 'segment'].astype(int)
balanced = pd.concat([X/np.sqrt(X.shape[1]) for X in namespace['prepared_tables'].values()], axis=1)
profiles = balanced.groupby(labels).mean().T
feature_names = {'avg_weekly_visits': 'Weekly visits', 'meeting_room_hours': 'Meeting hours',
    'event_space_hours': 'Event hours', 'guest_passes_issued': 'Guest passes',
    'lifetime_value': 'Lifetime revenue', 'n_renewals': 'Renewals'}
profiles.index = profiles.index.map(feature_names)
plt.rcParams.update({'font.size': 9, 'axes.titlesize': 10, 'axes.labelsize': 9,
                     'xtick.labelsize': 8, 'ytick.labelsize': 8})
fig, ax = plt.subplots(figsize=(6.3, 2.65), layout='constrained')
sns.heatmap(profiles, annot=True, fmt='.2f', center=0, cmap='RdBu_r', ax=ax,
            cbar_kws={'label': 'Balanced standardized mean'}, annot_kws={'size':9})
ax.set(xlabel='Final segment', ylabel='', title='The revenue and service-use differences behind the segments')
save(fig, 'final_profiles', 'Notebook Section 16; identical prepared features and saved final member labels.')

observed = namespace['clean_members'].loc[labels.index].join(labels.rename('segment'))
fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.5), layout='constrained')
for ax, column, name in zip(axes, ['lifetime_value', 'avg_weekly_visits'], ['Recorded lifetime revenue', 'Weekly attendance']):
    d = observed[['segment', column]].copy(); d[column]=np.log1p(d[column])
    sns.boxplot(data=d, x='segment', y=column, showfliers=False, color='#8fc7b8', ax=ax, linewidth=.8)
    ax.set(title=name, xlabel='Segment', ylabel='log(1 + observed value)')
save(fig, 'observed_distributions', 'Notebook Section 16; same observed distributions; outlier markers hidden, records retained.')

stability = pd.read_csv(ROOT / 'outputs/deliverable2/integrated_stability_checks.csv')
display_names = {'80% population + refit prep + merge': '80% resamples (mean)',
    '99th percentile caps': 'Percentile caps', 'MinMax scaling': 'MinMax scaling',
    'KNN imputation': 'KNN imputation', 'Exclude service contradictions': 'Remove contradictions'}
g=stability.groupby('check', sort=False)['ARI vs final'].mean()
fig, ax=plt.subplots(figsize=(6.3, 2.0), layout='constrained')
ax.barh([display_names[k] for k in g.index], g.values, color=['#087f6d', '#a65b16', '#a65b16', '#087f6d', '#087f6d'])
for y, v in enumerate(g.values): ax.text(v+.01, y, f'{v:.3f}', va='center', fontsize=8)
ax.set(xlim=(0, 1.1), xlabel='Adjusted Rand index against the baseline final labels', ylabel='')
ax.invert_yaxis()
save(fig, 'integrated_sensitivity', 'Notebook Section 15 integrated validation; integrated_stability_checks.csv.')
(DEST/'figure_manifest.json').write_text(json.dumps(manifest, indent=2)+'\n')
print(f'Exported figures to {DEST}')
