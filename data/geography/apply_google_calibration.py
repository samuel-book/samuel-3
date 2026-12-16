#!/usr/bin/env python3
"""
Correct the modelled travel times to Google Maps times for 11am on a Tuesday.

Fits, on the 100 routes in google_calibration_100/comparison.csv:

  Google minutes = a + b * t + c * min(t, 30) + d * ends * min(t, 30) / 30

where t is the modelled time and `ends` is how many ends of the trip are in
London (0, 1 or 2). So short trips have their own slope, and the London delay
builds up over the first 30 modelled minutes.

Run in data/geography. Reads the original matrices and writes new files:
  pivoted_time_google_tues11am.csv
  inter_hospital_pivoted_time_google_tues11am.csv
  closest_units_google_tues11am.csv   (closest-unit fields, one row per LSOA)
London = LSOAs whose ambulance service in demographics.csv is London, and
hospitals in those LSOAs.
"""
import numpy as np
import pandas as pd

# The matrices also hold in_london and <postcode>_google columns; use only the original times
ORIGINAL = r'^(?!in_london$)(?!.*_google$)'

routes = pd.read_csv('google_calibration_100/comparison.csv')
demographics = pd.read_csv('demographics.csv', usecols=['LSOA', 'ambulance_service'])
hospitals = pd.read_csv('stroke_hospitals_2025.csv')
lsoa_names = pd.read_csv('lsoa_coordinates.csv').set_index('LSOA11CD')['LSOA']
lsoa_time = pd.read_csv('pivoted_time.csv', index_col=0).filter(regex=ORIGINAL)
lsoa_km = pd.read_csv('pivoted_distance_km.csv', index_col=0)
unit_time = pd.read_csv('inter_hospital_pivoted_time.csv', index_col=0).filter(regex=ORIGINAL)
unit_km = pd.read_csv('inter_hospital_pivoted_distance.csv', index_col=0)

# London areas and hospitals
demographics['key'] = demographics['LSOA'].str.upper().str.replace(r"[ ']", '', regex=True)
london_lsoas = set(demographics.loc[demographics['ambulance_service'] == 'London', 'key'])
london_units = set(hospitals.loc[hospitals['LSOA11CD'].map(lsoa_names).isin(london_lsoas), 'Postcode'])


def terms(t, ends):
    short = np.minimum(t, 30)
    return [np.ones_like(t), t, short, ends * short / 30]


# Fit by least squares
ends = routes['origin'].isin(london_lsoas).astype(int) + routes['destination'].isin(london_units)
design = np.column_stack(terms(routes['model_min'].to_numpy(float), ends.to_numpy(float)))
coefficients = np.linalg.lstsq(design, routes['google_traffic_min'].to_numpy(float), rcond=None)[0]
print('Coefficients a, b, c, d:', coefficients.round(3))


def correct(times, origins_in_london):
    ends = np.add.outer(np.asarray(origins_in_london, float), times.columns.isin(list(london_units)).astype(float))
    parts = terms(times.to_numpy(float), ends)
    total = sum(c * p for c, p in zip(coefficients, parts))
    return pd.DataFrame(total, index=times.index, columns=times.columns).round(1)


new_lsoa = correct(lsoa_time, lsoa_time.index.isin(list(london_lsoas)))
new_unit = correct(unit_time, unit_time.index.isin(list(london_units)))
for unit in new_unit.index:
    new_unit.loc[unit, unit] = 0.0   # no journey from a unit to itself
new_lsoa.to_csv('pivoted_time_google_tues11am.csv')
new_unit.to_csv('inter_hospital_pivoted_time_google_tues11am.csv')


def closest(times, km, rows, columns):
    """Shortest time; ties broken by the shorter distance."""
    t, d = times.loc[rows, columns].to_numpy(float), km.loc[rows, columns].to_numpy(float)
    low = t.min(axis=1, keepdims=True)
    return np.array(columns)[np.where(t == low, d, np.inf).argmin(axis=1)], low.ravel()


ivt = hospitals.loc[hospitals['Use_IVT'] == 1, 'Postcode'].tolist()
mt = hospitals.loc[hospitals['Use_MT'] == 1, 'Postcode'].tolist()
units = pd.DataFrame({'LSOA': demographics['LSOA']})
keys = demographics['key']
units['closest_ivt_unit'], units['closest_ivt_unit_time'] = closest(new_lsoa, lsoa_km, keys, ivt)
units['closest_mt_unit'], units['closest_mt_unit_time'] = closest(new_lsoa, lsoa_km, keys, mt)
to_unit, to_time = closest(new_unit, unit_km, ivt, mt)
transfer = pd.DataFrame({'unit': to_unit, 'time': to_time}, index=ivt)
transfer.loc[mt, 'unit'], transfer.loc[mt, 'time'] = mt, 0.0
units['closest_mt_transfer'] = units['closest_ivt_unit'].map(transfer['unit'])
units['closest_mt_transfer_time'] = units['closest_ivt_unit'].map(transfer['time'])
units['total_mt_time'] = (units['closest_ivt_unit_time'] + units['closest_mt_transfer_time']).round(1)
units.to_csv('closest_units_google_tues11am.csv', index=False)
print(f'Wrote corrected matrices and closest units for {len(units)} LSOAs')
