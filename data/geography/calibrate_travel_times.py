#!/usr/bin/env python3
"""
Calibrate a modelled road travel-time matrix against Google Maps.

Works with any origin-by-destination matrix in wide CSV format (first column =
origin ID, other columns = destination IDs, values = minutes). Four steps:

  sample   choose routes spread across travel times and distances
  fetch    get Google Maps driving times for them (Google Routes API)
  analyse  compare model with Google; fit and cross-validate calibrations
  apply    write a calibrated copy of a travel-time matrix

`fetch` needs your own Google Maps Platform key, with the Routes API enabled,
in the environment variable GOOGLE_MAPS_API_KEY. The key is never written to
disk. Check Google's current pricing and its terms on storing and reusing
results before running it.

Example (the settings used in data/geography):

  python calibrate_travel_times.py sample --times pivoted_time.csv \
      --distances pivoted_distance_km.csv \
      --origins lsoa_coordinates.csv --origin-cols LSOA lat long \
      --destinations stroke_hospitals_2025.csv --destination-cols Postcode lat long \
      --exclude neighbour_imputed_replacements.csv --exclude-cols LSOA hospital \
      --n 250 --out google_calibration
  python calibrate_travel_times.py fetch   --out google_calibration
  python calibrate_travel_times.py analyse --out google_calibration
  python calibrate_travel_times.py apply   --out google_calibration \
      --times pivoted_time.csv --to pivoted_time_calibrated.csv

Without a key, look up a smaller set of routes by hand instead of `fetch`:

  sheet       make a spreadsheet of routes with Google Maps links
  read-sheet  read the times typed into it, ready for `analyse`

  python calibrate_travel_times.py sheet --from google_calibration \
      --n 50 --out google_calibration_manual
  (fill in the yellow columns of google_calibration_manual/lookup_sheet.xlsx)
  python calibrate_travel_times.py read-sheet --out google_calibration_manual
  python calibrate_travel_times.py analyse --target traffic --out google_calibration_manual

Times collected some other way can be loaded from a CSV with the columns Origin,
Destination, Distance ('59 mi') and Duration ('1 hr 13 mins') using `read-csv`.

For a second set of different routes, run `sheet` with a new --out folder and
--skip google_calibration_manual; pool the sets with `analyse ... --also FOLDER`.

Requires numpy, pandas, matplotlib (for the plot) and openpyxl (for the sheet).
"""
import argparse
import json
import os
import re
import time
import urllib.error
import urllib.request
from fnmatch import fnmatch
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

ENDPOINT = 'https://routes.googleapis.com/directions/v2:computeRoutes'
FIELDS = 'routes.duration,routes.staticDuration,routes.distanceMeters'
# Google result columns: usual time without traffic, and time with predicted traffic
TARGETS = {'typical': 'google_min', 'traffic': 'google_traffic_min'}


def km_between(lat1, lon1, lat2, lon2):
    """Straight-line (great circle) distance in km."""
    a1, o1, a2, o2 = (np.radians(np.asarray(v, float)) for v in (lat1, lon1, lat2, lon2))
    h = np.sin((a2 - a1) / 2) ** 2 + np.cos(a1) * np.cos(a2) * np.sin((o2 - o1) / 2) ** 2
    return 12742 * np.arcsin(np.sqrt(h))


def original_times(path, ignore):
    """Time matrix without columns that are not destinations (patterns such as *_google)."""
    times = pd.read_csv(path, index_col=0)
    return times[[c for c in times.columns if not any(fnmatch(c, pattern) for pattern in ignore)]]


def coordinates(path, cols):
    table = pd.read_csv(path, usecols=cols, dtype={cols[0]: str})[cols]
    table.columns = ['id', 'lat', 'lon']
    if table['id'].duplicated().any():
        raise SystemExit(f'Duplicate IDs in {path}')
    return table.set_index('id')


# ---------------------------------------------------------------- sample
def sample(args):
    out = Path(args.out)
    target = out / 'routes.csv'
    if target.exists() and not args.overwrite:
        raise SystemExit(f'{target} exists; use --overwrite to draw a new sample')
    times = original_times(args.times, args.ignore_cols)
    distances = pd.read_csv(args.distances, index_col=0).loc[times.index, times.columns]
    origins = coordinates(args.origins, args.origin_cols)
    destinations = coordinates(args.destinations, args.destination_cols)
    for name, ids, table in (('origins', times.index, origins),
                             ('destinations', times.columns, destinations)):
        missing = ~ids.astype(str).isin(table.index)
        if missing.any():
            print(f'{missing.sum()} {name} have no coordinates and cannot be sampled')

    rng = np.random.default_rng(args.seed)
    t = times.to_numpy(float)
    edges = args.bands
    per_band = np.full(len(edges) - 1, args.n // (len(edges) - 1))
    per_band[:args.n % len(per_band)] += 1
    excluded = set()
    if args.exclude:
        pairs = pd.read_csv(args.exclude, dtype=str)[args.exclude_cols]
        excluded = set(map(tuple, pairs.to_numpy()))

    used, chosen = set(), []
    for low, high, n in zip(edges[:-1], edges[1:], per_band):
        # A large random pool from this time band, then filtered
        rows, cols = np.nonzero((t >= low) & (t < high) & (t > 0))
        pick = rng.choice(len(rows), min(len(rows), 60 * n), replace=False)
        pool = pd.DataFrame({'origin': times.index[rows[pick]].astype(str),
                             'destination': times.columns[cols[pick]].astype(str),
                             'model_min': t[rows[pick], cols[pick]],
                             'model_km': distances.to_numpy(float)[rows[pick], cols[pick]]})
        pool = pool[pool['origin'].isin(origins.index)
                    & pool['destination'].isin(destinations.index)
                    & ~pool['origin'].isin(used)]
        pool = pool[[p not in excluded for p in zip(pool['origin'], pool['destination'])]]
        pool = pool.drop_duplicates('origin')
        # Within the band, spread the sample across distance: one route per distance slice
        pool = pool.sort_values('model_km', kind='stable').reset_index(drop=True)
        slices = [s for s in np.array_split(np.arange(len(pool)), n) if len(s)]
        band = pool.iloc[[rng.choice(s) for s in slices]].copy()
        if len(band) < n:
            print(f'Only {len(band)} of {n} routes available for {low}-{high} min')
        band['band'] = f'{low:g}-{high:g}'
        used |= set(band['origin'])
        chosen.append(band)

    routes = pd.concat(chosen, ignore_index=True)
    for end, table in (('origin', origins), ('destination', destinations)):
        routes[f'{end}_lat'] = table['lat'].reindex(routes[end]).to_numpy()
        routes[f'{end}_lon'] = table['lon'].reindex(routes[end]).to_numpy()
    routes['straight_km'] = km_between(routes['origin_lat'], routes['origin_lon'],
                                       routes['destination_lat'], routes['destination_lon']).round(2)
    routes.insert(0, 'route_id', np.arange(1, len(routes) + 1))
    out.mkdir(parents=True, exist_ok=True)
    routes.to_csv(target, index=False)
    print(f'Wrote {len(routes)} routes to {target}')
    print(routes.groupby('band', sort=False)[['model_min', 'model_km']]
          .agg(['count', 'min', 'median', 'max']).round(1).to_string())
    short = routes['straight_km'] > routes['model_km'] + 1
    print(f'{short.sum()} routes have a modelled road distance over 1 km shorter than the straight line')


# ---------------------------------------------------------------- fetch
def departure(args):
    """Departure as UTC text: the given local time, or 11:00 next Tuesday."""
    zone = ZoneInfo(args.timezone)
    now = datetime.now(zone)
    if args.depart:
        when = datetime.fromisoformat(args.depart).replace(tzinfo=zone)
    else:
        when = (now + timedelta(days=(1 - now.weekday()) % 7 or 7)).replace(
            hour=11, minute=0, second=0, microsecond=0)
    if when <= now:
        raise SystemExit('Departure time must be in the future')
    return when.astimezone(ZoneInfo('UTC')).strftime('%Y-%m-%dT%H:%M:%SZ')


def ask_google(route, depart, key):
    def point(end):
        return {'location': {'latLng': {'latitude': route[f'{end}_lat'],
                                        'longitude': route[f'{end}_lon']}}}
    body = {'origin': point('origin'), 'destination': point('destination'),
            'travelMode': 'DRIVE', 'routingPreference': 'TRAFFIC_AWARE_OPTIMAL',
            'departureTime': depart}
    request = urllib.request.Request(
        ENDPOINT, data=json.dumps(body).encode(), method='POST',
        headers={'Content-Type': 'application/json', 'X-Goog-Api-Key': key,
                 'X-Goog-FieldMask': FIELDS})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(request, timeout=30) as reply:
                found = json.load(reply).get('routes')
            return found[0] if found else None
        except urllib.error.HTTPError as error:
            if error.code in (429, 500, 503) and attempt < 4:
                time.sleep(2 ** attempt)
                continue
            raise SystemExit(f'Google returned {error.code}: {error.read().decode()[:500]}')


def fetch(args):
    key = os.environ.get('GOOGLE_MAPS_API_KEY')
    if not key:
        raise SystemExit('Set the environment variable GOOGLE_MAPS_API_KEY first')
    out = Path(args.out)
    routes = pd.read_csv(out / 'routes.csv')
    target = out / 'google_times.csv'
    done = pd.read_csv(target) if target.exists() else pd.DataFrame()
    if len(done):
        # Resume with the same departure time, so all routes are comparable
        depart = done['depart_utc'].iloc[0]
        check = done.merge(routes, on='route_id', suffixes=('', '_r'))
        if len(check) != len(done) or (check['origin'] != check['origin_r']).any() \
                or (check['destination'] != check['destination_r']).any():
            raise SystemExit(f'{target} belongs to a different sample; move it away first')
        routes = routes[~routes['route_id'].isin(done['route_id'])]
        if len(routes) and datetime.fromisoformat(depart.replace('Z', '+00:00')) <= datetime.now(ZoneInfo('UTC')):
            raise SystemExit('The earlier departure time has passed; move google_times.csv away and start again')
    else:
        depart = departure(args)
    print(f'{len(routes)} routes to fetch, departing {depart} (UTC)')
    for count, route in enumerate(routes.to_dict('records'), 1):
        found = ask_google(route, depart, key)
        row = {'route_id': route['route_id'], 'origin': route['origin'],
               'destination': route['destination'], 'depart_utc': depart,
               'google_min': None, 'google_traffic_min': None, 'google_km': None}
        if found:
            row['google_min'] = round(float(found['staticDuration'].rstrip('s')) / 60, 2)
            row['google_traffic_min'] = round(float(found['duration'].rstrip('s')) / 60, 2)
            row['google_km'] = found.get('distanceMeters', 0) / 1000
        pd.DataFrame([row]).to_csv(target, mode='a', header=not target.exists(), index=False)
        if count % 25 == 0:
            print(f'  {count} done')
        time.sleep(0.1)
    print(f'Results in {target}')


# ---------------------------------------------------------------- manual look-up
SHEET_INPUTS = ['Shortest time', 'Longest time', 'Distance (miles)', 'Notes']


def sheet(args):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    out = Path(args.out)
    target = out / 'lookup_sheet.xlsx'
    if target.exists():
        raise SystemExit(f'{target} exists and may hold typed-in times; move it away first')
    routes = pd.read_csv(Path(args.source) / 'routes.csv')
    for folder in args.skip:
        routes = routes[~routes['route_id'].isin(pd.read_csv(Path(folder) / 'routes.csv')['route_id'])]
    bands = [band for _, band in routes.groupby('band', sort=False)]
    chosen = []
    for i, band in enumerate(bands):
        n = min(args.n // len(bands) + (i < args.n % len(bands)), len(band))
        # Evenly spaced across distance within each time band
        order = band.sort_values('model_km', kind='stable')
        chosen.append(order.iloc[((np.arange(n) + 0.5) * len(order) / n).astype(int)])
    routes = pd.concat(chosen)
    out.mkdir(parents=True, exist_ok=True)
    routes.to_csv(out / 'routes.csv', index=False)

    book = Workbook()
    page = book.active
    page.title = 'Routes'
    page.append(['Route', 'From', 'To', 'Google Maps link'] + SHEET_INPUTS)
    # Shuffled, and without modelled times, so that they cannot sway what is typed in
    for route in routes.sample(frac=1, random_state=args.seed).to_dict('records'):
        link = ('https://www.google.com/maps/dir/?api=1'
                f"&origin={route['origin_lat']},{route['origin_lon']}"
                f"&destination={route['destination_lat']},{route['destination_lon']}&travelmode=driving")
        page.append([route['route_id'], route['origin'], route['destination'], 'Open route'])
        cell = page.cell(page.max_row, 4)
        cell.hyperlink = link
        cell.font = Font(color='0563C1', underline='single')
        for column in range(5, 9):
            cell = page.cell(page.max_row, column)
            cell.fill = PatternFill('solid', fgColor='FFF2CC')
            cell.number_format = '@'   # text, so 1:25 is not turned into a clock time
    for cell in page[1]:
        cell.font = Font(bold=True)
        cell.alignment = Alignment(wrap_text=True, vertical='top')
    for column, width in zip('ABCDEFGH', (8, 34, 12, 18, 14, 14, 14, 40)):
        page.column_dimensions[column].width = width
    page.freeze_panes = 'A2'

    notes = book.create_sheet('How to fill in')
    for text in [
            'Click "Open route". Google Maps opens with driving directions filled in.',
            'Change "Leave now" to "Depart at", and choose the same day and time for every route: '
            'a normal Tuesday at 11:00, outside school and bank holidays.',
            'Use the fastest route that Google lists (normally the top one).',
            'Google usually gives a range, such as 35-50 min. Type 35 in "Shortest time" and 50 in "Longest time". '
            'The midpoint is used. If there is only one time, fill in "Shortest time" only.',
            'Type times as minutes (85), or as hours and minutes (1:25, or 1 hr 25 min).',
            'Distance is optional, in miles as Google shows it.',
            'If a route has a ferry, or no route is found, say so in Notes. Leave the times blank if none is found.',
            'Part-filled sheets are fine: blank routes are skipped.']:
        notes.append([text])
        notes.cell(notes.max_row, 1).alignment = Alignment(wrap_text=True, vertical='top')
    notes.column_dimensions['A'].width = 100
    book.save(target)
    print(f'Wrote {len(routes)} routes to {target}')
    print(routes.groupby('band', sort=False)[['model_min', 'model_km']].agg(['count', 'min', 'max']).to_string())


def minutes(value):
    """Minutes from 85, '85', '85 min', '1:25' or '1 hr 25 min'; None if blank."""
    if value is None or str(value).strip() == '':
        return None
    text = str(value).strip().lower()
    for pattern in (r'(?P<m>\d+(\.\d+)?)\s*(m|min|mins|minutes)?',
                    r'(?P<h>\d+):(?P<m>\d{2})(:00)?',
                    r'(?P<h>\d+)\s*(h|hr|hrs|hour|hours)\s*((?P<m>\d+)\s*(m|min|mins|minutes)?)?'):
        match = re.fullmatch(pattern, text)
        if match:
            parts = match.groupdict()
            return 60 * float(parts.get('h') or 0) + float(parts['m'] or 0)
    raise ValueError(f'cannot read the time "{value}"')


def read_sheet(args):
    from openpyxl import load_workbook
    out = Path(args.out)
    routes = pd.read_csv(out / 'routes.csv').set_index('route_id')
    rows, problems = [], []
    for line in load_workbook(out / 'lookup_sheet.xlsx')['Routes'].iter_rows(min_row=2, values_only=True):
        route_id, origin, destination, _, low, high, miles = line[:7]
        if route_id is None:
            continue
        try:
            low, high = minutes(low), minutes(high)
            miles = None if miles is None or str(miles).strip() == '' else float(
                re.sub(r'\s*(mi|miles?)$', '', str(miles).strip().lower()))
            if low is None and high is None:
                continue
            low, high = (high if low is None else low), (low if high is None else high)
            if high < low:
                raise ValueError('longest time is below shortest time')
            if (routes.loc[route_id, ['origin', 'destination']] != [origin, destination]).any():
                raise ValueError('From/To do not match routes.csv')
        except (ValueError, KeyError) as error:
            problems.append(f'Route {route_id}: {error}')
            continue
        rows.append({'route_id': route_id, 'origin': origin, 'destination': destination,
                     'depart_utc': None, 'google_min': None, 'google_traffic_min': (low + high) / 2,
                     'google_km': None if miles is None else round(miles * 1.609344, 2)})
    if problems:
        raise SystemExit('Please correct these in the sheet:\n' + '\n'.join(problems))
    if not rows:
        raise SystemExit('No times have been typed into the sheet yet')
    table = pd.DataFrame(rows).astype({'google_km': float})
    table.to_csv(out / 'google_times.csv', index=False)
    print(f'Read {len(rows)} of {len(routes)} routes. Next: analyse --target traffic --out {out}')


def read_csv(args):
    """Read a CSV with Origin, Destination, Distance ('59 mi') and Duration ('1 hr 13 mins')."""
    out = Path(args.out)
    given = pd.read_csv(args.csv, dtype=str).dropna(subset=['Origin', 'Destination'])
    # 'NE14LP (Newcastle upon Tyne)' -> 'NE14LP'
    table = pd.DataFrame({'origin': given['Origin'].str.strip(),
                          'destination': given['Destination'].str.replace(r'\s*\(.*', '', regex=True).str.strip()})
    table['google_traffic_min'] = given['Duration'].map(minutes)
    parts = given['Distance'].str.strip().str.extract(r'^([\d.,]+)\s*(mi|km)$')
    if parts.isna().any().any():
        raise SystemExit('Distances must look like "59 mi" or "95 km"')
    table['google_km'] = (parts[0].str.replace(',', '').astype(float)
                          * parts[1].map({'mi': 1.609344, 'km': 1.0})).round(2)
    routes = pd.read_csv(Path(args.source) / 'routes.csv')
    keys = ['origin', 'destination']
    if table.duplicated(keys).any():
        raise SystemExit('The same route appears twice in the CSV')
    matched = table.merge(routes, on=keys, how='left', validate='one_to_one')
    if matched['route_id'].isna().any():
        raise SystemExit('Not in routes.csv:\n' + matched.loc[matched['route_id'].isna(), keys].to_string())
    matched['depart_utc'], matched['google_min'] = None, None
    out.mkdir(parents=True, exist_ok=True)
    matched[routes.columns].to_csv(out / 'routes.csv', index=False)
    matched[['route_id', *keys, 'depart_utc', 'google_min', 'google_traffic_min', 'google_km']].to_csv(
        out / 'google_times.csv', index=False)
    print(f'Matched {len(matched)} routes. Next: analyse --target traffic --out {out}')


# ---------------------------------------------------------------- analyse
def fit(kind, x, y):
    """Coefficients (intercept, slope) for google = intercept + slope * model."""
    if kind == 'none':
        return 0.0, 1.0
    if kind == 'offset':
        return float(np.mean(y - x)), 0.0 + 1.0
    if kind == 'scale':
        return 0.0, float(np.sum(x * y) / np.sum(x * x))
    slope, intercept = np.polyfit(x, y, 1)
    return float(intercept), float(slope)


def analyse(args):
    out = Path(args.out)
    target = TARGETS[args.target]
    folders = [out] + [Path(folder) for folder in args.also]
    data = pd.concat([pd.read_csv(folder / 'routes.csv').merge(
        pd.read_csv(folder / 'google_times.csv').drop(columns=['origin', 'destination']), on='route_id')
        for folder in folders], ignore_index=True)
    if data.duplicated(['origin', 'destination']).any():
        raise SystemExit('The same route appears in more than one folder')
    data = data.sort_values('model_min', kind='stable')   # bands in order when sets are pooled
    print(f"{data[target].isna().sum()} routes without a Google result are left out")
    data = data.dropna(subset=[target]).reset_index(drop=True)
    data['difference'] = data[target] - data['model_min']
    data['km_ratio'] = data['google_km'] / data['model_km'].where(data['model_km'] > 0)
    x, y = data['model_min'].to_numpy(), data[target].to_numpy()

    print(f'\nGoogle ({args.target}) minus model, minutes, by modelled time:')
    groups = data.groupby('band', sort=False)
    table = groups['difference'].agg(routes='count', mean='mean', sd='std', median='median')
    table['median_google/model'] = (data[target] / data['model_min']).groupby(data['band'], sort=False).median()
    table['median_km_ratio'] = groups['km_ratio'].median()
    print(table.round(2).to_string())
    spread = 1.96 * data['difference'].std()
    print(f"\nOverall: mean difference {data['difference'].mean():.1f} min, 95% limits of agreement "
          f"{data['difference'].mean() - spread:.1f} to {data['difference'].mean() + spread:.1f}; "
          f"correlation {np.corrcoef(x, y)[0, 1]:.3f}")

    # 10-fold cross-validation, same folds for every calibration
    folds = np.random.default_rng(args.seed).permutation(len(data)) % 10
    results = {}
    for kind in ('none', 'offset', 'scale', 'linear'):
        error = np.empty(len(data))
        for k in range(10):
            a, b = fit(kind, x[folds != k], y[folds != k])
            error[folds == k] = y[folds == k] - (a + b * x[folds == k])
        a, b = fit(kind, x, y)
        results[kind] = {'intercept': a, 'slope': b, 'cv_mae': float(np.abs(error).mean()),
                         'cv_rmse': float(np.sqrt((error ** 2).mean())), 'cv_bias': float(error.mean())}
    print('\nCalibrations (google = intercept + slope x model), errors cross-validated, minutes:')
    print(pd.DataFrame(results).T.round(3).to_string())
    best = min(results, key=lambda kind: results[kind]['cv_mae'])
    print(f'\nLowest cross-validated mean absolute error: {best}')

    print('\nLargest disagreements (check for ferries, or a poor start point):')
    worst = data.reindex(data['difference'].abs().sort_values(ascending=False).index).head(10)
    print(worst[['route_id', 'origin', 'destination', 'model_min', target, 'model_km', 'google_km']].to_string(index=False))

    with open(out / 'calibration.json', 'w') as handle:
        json.dump({'target': args.target, 'routes': len(data), 'best': best,
                   'model_range_min': [float(x.min()), float(x.max())],
                   'calibrations': results}, handle, indent=2)
    data.to_csv(out / 'comparison.csv', index=False)

    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig, (left, right) = plt.subplots(1, 2, figsize=(11, 5))
    line = np.array([0, x.max()])
    left.scatter(x, y, s=14, alpha=0.6)
    left.plot(line, line, color='grey', linestyle='--', label='Equal')
    a, b = results[best]['intercept'], results[best]['slope']
    if best != 'none':
        left.plot(line, a + b * line, color='C1', label=f'{best}: {a:.1f} + {b:.2f} x model')
    left.set(xlabel='Modelled time (minutes)', ylabel=f'Google time, {args.target} (minutes)')
    left.legend()
    right.axhline(0, color='grey', linestyle='--')
    right.scatter(x, data['difference'], s=14, alpha=0.6)
    right.set(xlabel='Modelled time (minutes)', ylabel='Google minus model (minutes)')
    fig.tight_layout()
    fig.savefig(out / 'calibration.png', dpi=200)
    print(f'\nSaved calibration.json, comparison.csv and calibration.png in {out}')


# ---------------------------------------------------------------- apply
def apply(args):
    source, destination = Path(args.times), Path(args.to)
    if destination.exists():
        raise SystemExit(f'{destination} exists; choose another name')
    with open(Path(args.out) / 'calibration.json') as handle:
        saved = json.load(handle)
    kind = args.kind or saved['best']
    c = saved['calibrations'][kind]
    times = original_times(source, args.ignore_cols)
    # A zero time is a unit to itself, so it stays zero; no time may go below zero
    new = (c['intercept'] + c['slope'] * times).clip(lower=0).where(times > 0, 0).where(times.notna())
    new.round(1).to_csv(destination)
    low, high = saved['model_range_min']
    print(f"Applied {kind}: {c['intercept']:.2f} + {c['slope']:.3f} x model -> {destination}")
    print(f"{float((times > high).to_numpy().mean()):.1%} of times are above the calibrated range "
          f"({low:g}-{high:g} min) and are extrapolated")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    steps = parser.add_subparsers(dest='step', required=True)
    def step(name, function):
        p = steps.add_parser(name)
        p.set_defaults(run=function)
        p.add_argument('--out', required=True, help='folder for this calibration')
        return p
    p = step('sample', sample)
    p.add_argument('--times', required=True)
    p.add_argument('--distances', required=True)
    p.add_argument('--origins', required=True)
    p.add_argument('--origin-cols', nargs=3, required=True, metavar=('ID', 'LAT', 'LON'))
    p.add_argument('--destinations', required=True)
    p.add_argument('--destination-cols', nargs=3, required=True, metavar=('ID', 'LAT', 'LON'))
    p.add_argument('--exclude', help='CSV of origin-destination pairs to leave out')
    p.add_argument('--exclude-cols', nargs=2, metavar=('ORIGIN', 'DESTINATION'))
    p.add_argument('--n', type=int, default=250)
    p.add_argument('--bands', type=float, nargs='+', default=[0, 10, 20, 30, 45, 60, 80, 100, 130, 180])
    p.add_argument('--seed', type=int, default=42)
    p.add_argument('--overwrite', action='store_true')
    ignore = {'nargs': '*', 'default': ['in_london', '*_google'],
              'help': 'columns of the time matrix that are not destinations (patterns allowed)'}
    p.add_argument('--ignore-cols', **ignore)
    p = step('fetch', fetch)
    p.add_argument('--depart', help='local time such as 2027-01-12T11:00 (default: 11:00 next Tuesday)')
    p.add_argument('--timezone', default='Europe/London')
    p = step('sheet', sheet)
    p.add_argument('--from', dest='source', required=True, help='folder holding the full routes.csv')
    p.add_argument('--skip', nargs='+', default=[], metavar='FOLDER',
                   help='earlier sheet folders whose routes should not be repeated')
    p.add_argument('--n', type=int, default=50)
    p.add_argument('--seed', type=int, default=42)
    step('read-sheet', read_sheet)
    p = step('read-csv', read_csv)
    p.add_argument('--csv', required=True, help='CSV with Origin, Destination, Distance, Duration')
    p.add_argument('--from', dest='source', required=True, help='folder holding the full routes.csv')
    p = step('analyse', analyse)
    p.add_argument('--also', nargs='+', default=[], metavar='FOLDER',
                   help='further folders to pool with --out (results are saved in --out)')
    p.add_argument('--target', choices=TARGETS, default='typical',
                   help='typical = without live traffic; traffic = predicted traffic at departure')
    p.add_argument('--seed', type=int, default=42)
    p = step('apply', apply)
    p.add_argument('--times', required=True)
    p.add_argument('--to', required=True)
    p.add_argument('--ignore-cols', **ignore)
    p.add_argument('--kind', choices=['offset', 'scale', 'linear'])
    args = parser.parse_args()
    args.run(args)


if __name__ == '__main__':
    main()
