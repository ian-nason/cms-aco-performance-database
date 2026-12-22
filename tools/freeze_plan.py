#!/usr/bin/env python3
"""Freeze plan.json for cms-aco-performance from the lane's verified download
evidence (source locks + profiles + catalog metadata + dictionary resolution).

Run once per source refresh; the frozen plan is the build's identity contract.
"""
import csv
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SCR = Path('/home/inason/datapond-scratch/run-20261222-fable/cms-aco')

plan_dl = {r['uuid']: r for r in json.loads((SCR / 'evidence/download_plan.json').read_text())['records']}
locks = {json.loads(l)['uuid']: json.loads(l) for l in (SCR / 'evidence/source_locks.jsonl').read_text().splitlines()}
profiles = {p['uuid']: p for p in json.loads((SCR / 'evidence/profile.json').read_text())}
dicts = json.loads((SCR / 'evidence/dictionary_urls.json').read_text())
dict_by_alias = {d['alias']: d for d in dicts if 'error' not in d}

FAMILY_PREFIX = {
    'results': 'results',
    'organizations': 'organizations',
    'participants': 'participants',
    'county_beneficiaries': 'county_assigned',
}

PERIOD_NOTES = {
    ('results', '2013-12-31'): 'First-agreement interim/first performance periods; ACOs that started April or July 2012 have first performance periods beginning in 2012. Not comparable to 12-month performance years.',
    ('results', '2019-01-31'): 'January-start PY2019 file; 166 of 475 rows are the six-month January-June 2019 performance period (Participation_Six_Months = 1).',
    ('results', '2019-07-01oc1'): 'July 1 - December 31, 2019 six-month performance period (Pathways to Success July 2019 start cohort; all rows Participation_Six_Months = 1). Overlaps calendar 2019 with the January-start file; never sum the two 2019 files.',
    ('results', '2025-01-01'): 'PY2025 PUF carries ACO PC Flex Model fields; EarnSaveLoss excludes PC Flex settlement adjustments (see EarnSaveLoss_FLEX). Sav_rate is a fraction in this vintage (percent in PY2024).',
}


def table_name(role: str, vintage: str) -> str:
    prefix = FAMILY_PREFIX[role]
    year = vintage[:4]
    if 'oc1' in vintage:
        return f'{prefix}_{year}_07'
    return f'{prefix}_{year}'


def main() -> None:
    files = []
    for uuid, lk in locks.items():
        r = plan_dl[uuid]
        p = profiles[uuid]
        assert p['sha256'] == lk['sha256'] and p['bytes'] == lk['bytes']
        temporal = (r.get('temporal') or [{}])
        t0 = temporal[0] if isinstance(temporal, list) else {}
        alias = None
        db = r.get('described_by') or {}
        db_url = db.get('downloadURL', '')
        if db_url.startswith('https://data.cms.gov/resources/'):
            alias = db_url.replace('https://data.cms.gov', '')
        dict_files = []
        if alias and alias in dict_by_alias:
            dict_files = dict_by_alias[alias]['files']
        files.append({
            'role': r['role'],
            'family_title': r['title'].split(' : ')[0],
            'title': r['title'],
            'vintage': r['vintage'],
            'table': table_name(r['role'], r['vintage']),
            'dataset_uuid': uuid,
            'url': r['url'],
            'file': lk['file'],
            'bytes': lk['bytes'],
            'sha256': lk['sha256'],
            'last_modified': lk['last_modified'],
            'retrieved_utc': lk['retrieved_utc'],
            'catalog_modified': r['modified'],
            'catalog_temporal_start': t0.get('startDate'),
            'catalog_temporal_end': t0.get('endDate'),
            'encoding': p['encoding'],
            'rows': p['n_rows'],
            'cols': p['n_cols'],
            'header': p['header'],
            'dictionary_title': db.get('title'),
            'dictionary_page': db_url,
            'dictionary_files': dict_files,
            'period_note': PERIOD_NOTES.get((r['role'], r['vintage']), ''),
        })

    files.sort(key=lambda f: (f['role'], f['vintage']))
    tables = [f['table'] for f in files]
    assert len(set(tables)) == len(tables) == 52, sorted(tables)
    out = {
        'dataset_id': 'cms-aco-performance',
        'frozen_utc': max(f['retrieved_utc'] for f in files),
        'catalog': 'https://data.cms.gov/data.json (retrieved 2026-12-22T23:27:24Z)',
        'landing_results': 'https://data.cms.gov/medicare-shared-savings-program/performance-year-financial-and-quality-results',
        'methodology': 'https://data.cms.gov/resources/performance-year-financial-and-quality-results-methodology',
        'n_files': len(files),
        'total_rows': sum(f['rows'] for f in files),
        'files': files,
    }
    (REPO / 'plan.json').write_text(json.dumps(out, indent=1) + '\n')
    print('plan.json frozen:', len(files), 'files,', out['total_rows'], 'rows')
    from collections import Counter
    print(Counter(f['role'] for f in files))


if __name__ == '__main__':
    main()
