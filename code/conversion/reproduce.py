"""Run fnirs_bids.convert with the bundled census inputs and sourcedata/ as the release root (enrichment_pipeline)."""
import argparse, json, os, sys
ap = argparse.ArgumentParser()
for k in ('--id', '--source', '--inputs', '--out', '--work', '--config', '--commit'):
    ap.add_argument(k, required=k not in ('--config',))
a = ap.parse_args()
sys.path.insert(0, os.getcwd())
from fnirs_bids import convert as C
plan = json.load(open(os.path.join(a.inputs, 'plan_row.json')))
row = json.load(open(os.path.join(a.inputs, 'census_row.json')))
old = plan['local_path'].rstrip('/')
src = os.path.abspath(a.source)
def reroot(x):
    if isinstance(x, str):
        return x.replace(old, src)
    if isinstance(x, list):
        return [reroot(v) for v in x]
    if isinstance(x, dict):
        return {k: reroot(v) for k, v in x.items()}
    return x
plan = reroot(plan); row = reroot(row)
# Rebuild the inventory from the original archive without shipping a filename list.
import zipfile
with open(os.path.join(a.inputs, 'source_spec.json')) as stream:
    spec = json.load(stream)
with zipfile.ZipFile(os.path.join(src, spec['archive'])) as archive:
    names = [i.filename for i in archive.infolist()
             if i.filename.endswith('.nirs') and '__MACOSX' not in i.filename.split('/')
             and not os.path.basename(i.filename).startswith('.')]
pairs = {os.path.basename(name)[:-5].split('_', 1)[0] for name in names}
expected = {label + '_' + task + '.nirs' for label in pairs for task in spec['expected_tasks']}
if (len(names) != spec['expected_recordings'] or len(pairs) != spec['expected_participants']
        or {os.path.basename(name) for name in names} != expected):
    raise ValueError('Source archive does not match the expected participant and task counts')
meas = {'recordings': [{'format': spec['format'], 'path': spec['archive'] + '!' + name}
                       for name in names]}
C.load_plan = lambda pid: plan
C.load_row = lambda cid: row
C.load_measure = lambda cid: meas
argv = ['--id', a.id, '--out', a.out, '--work', a.work, '--commit', a.commit, '--limit', '0']
if a.config and os.path.exists(a.config):
    argv += ['--config', a.config]
sys.exit(C.main(argv))
