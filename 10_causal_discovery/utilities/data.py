"""Load the core variables from the cleaned national audit data (cleaned_data.csv).

Patient-level data are read from the project data folder each time and are never copied into this folder."""
from pathlib import Path

import numpy as np
import pandas as pd

FOLDER = Path(__file__).resolve().parents[1]
DATA_DIR = FOLDER.parent / 'data' / 'sam3'
DATA_FILE = DATA_DIR / 'cleaned_data.csv'
EVENT_ORDER_FILE = DATA_DIR / 'event_order.csv'
OUTPUT_DIR = FOLDER / 'output'
SEED, N_GROUPS = 42, 5
OUTCOME = 'discharge_disability'

# ---------------------------------------------------------------- the order of events
# The 'order' column of event_order.csv holds one of three things:
#   a number            when the field arises, such as 5 (decimals are allowed)
#   a range             such as '11 to 13': it arises somewhere in that range
#   order_not_known     nothing is known, so the field could be a cause or an effect of any other
# One field cannot cause another if it arises later wherever the two fall within their ranges.
# Fields that share a number have no known order between them.
NOT_KNOWN = 'order_not_known'


def read_order(text):
    """Turn one entry of the order column into the earliest and latest point at which the field can arise."""
    text = str(text).strip()
    if text == NOT_KNOWN:
        return -np.inf, np.inf
    parts = [float(part) for part in text.split(' to ')]
    assert len(parts) in (1, 2) and np.isfinite(parts).all() and parts[0] <= parts[-1], f'Cannot read the order "{text}"'
    return parts[0], parts[-1]


def load_event_order(path=EVENT_ORDER_FILE):
    """Read and check the event order, sorted by the earliest possible time (fields of unknown order go last)."""
    table = pd.read_csv(path, dtype=str)
    assert table['field'].is_unique, 'A field appears twice in the event order'
    assert table['order'].notna().all(), f'Every field needs an order: use {NOT_KNOWN} if it is not known'
    assert set(table['core']) <= {'yes', 'no'}, "The 'core' column must be yes or no"
    table[['earliest', 'latest']] = [read_order(v) for v in table['order']]
    return table.sort_values('earliest', kind='stable', key=lambda c: c.replace(-np.inf, np.inf)).reset_index(drop=True)


EVENT_ORDER = load_event_order()
ORDER_OF = {row.field: (row.earliest, row.latest) for row in EVENT_ORDER.itertuples()}

# ---------------------------------------------------------------- the variables
# name: (field in the event order, label). Names that differ from the field are recoded in prepare() below.
VARIABLES = {
    'male': ('male', 'Male'), 'age': ('age', 'Age'), 'white': ('ethnicity', 'White ethnicity'),
    'thrombectomy_centre': ('thrombectomy_centre', 'Thrombectomy centre'), 'year': ('year', 'Year'),
    'winter': ('month', 'Winter'),
    'diabetes': ('diabetes', 'Diabetes'), 'hypertension': ('hypertension', 'Hypertension'),
    'any_afib_diagnosis': ('any_afib_diagnosis', 'Atrial fibrillation'),
    'congestive_heart_failure': ('congestive_heart_failure', 'Heart failure'),
    'prior_stroke_tia': ('prior_stroke_tia', 'Prior stroke or TIA'),
    'prior_disability': ('prior_disability', 'Prior disability'),
    'afib_antiplatelet': ('afib_antiplatelet', 'Antiplatelet'), 'afib_anticoagulant': ('afib_anticoagulant', 'Anticoagulant'),
    'afib_vit_k_anticoagulant': ('afib_vit_k_anticoagulant', 'Vitamin K anticoagulant'),
    'infarction': ('infarction', 'Ischaemic stroke'), 'onset_during_sleep': ('onset_during_sleep', 'Onset in sleep'),
    'weekend': ('weekday', 'Weekend arrival'), 'night': ('arrival_time_3_hour_period', 'Night arrival'),
    'lvo': ('lvo', 'LVO'), 'stroke_severity': ('stroke_severity', 'Stroke severity'),
    'nihss_arrival_loc': ('nihss_arrival_loc', 'Consciousness'),
    'nihss_arrival_loc_questions': ('nihss_arrival_loc_questions', 'Answers questions'),
    'nihss_arrival_loc_commands': ('nihss_arrival_loc_commands', 'Follows commands'),
    'nihss_arrival_best_gaze': ('nihss_arrival_best_gaze', 'Gaze'), 'nihss_arrival_visual': ('nihss_arrival_visual', 'Vision'),
    'nihss_arrival_facial_palsy': ('nihss_arrival_facial_palsy', 'Face'),
    'nihss_arrival_motor_arm_left': ('nihss_arrival_motor_arm_left', 'Left arm'),
    'nihss_arrival_motor_arm_right': ('nihss_arrival_motor_arm_right', 'Right arm'),
    'nihss_arrival_motor_leg_left': ('nihss_arrival_motor_leg_left', 'Left leg'),
    'nihss_arrival_motor_leg_right': ('nihss_arrival_motor_leg_right', 'Right leg'),
    'nihss_arrival_limb_ataxia': ('nihss_arrival_limb_ataxia', 'Ataxia'),
    'nihss_arrival_sensory': ('nihss_arrival_sensory', 'Sensation'),
    'nihss_arrival_best_language': ('nihss_arrival_best_language', 'Language'),
    'nihss_arrival_dysarthria': ('nihss_arrival_dysarthria', 'Dysarthria'),
    'nihss_arrival_extinction_inattention': ('nihss_arrival_extinction_inattention', 'Inattention'),
    'onset_known': ('onset_known', 'Onset known'), 'precise_onset_known': ('precise_onset_known', 'Precise onset known'),
    'arrive_by_ambulance': ('arrive_by_ambulance', 'Ambulance'),
    'call_to_ambulance_arrival_time': ('call_to_ambulance_arrival_time', 'Time: call to ambulance'),
    'ambulance_on_scene_time': ('ambulance_on_scene_time', 'Time: on scene'),
    'ambulance_travel_to_hospital_time': ('ambulance_travel_to_hospital_time', 'Time: travel to hospital'),
    'ambulance_wait_time_at_hospital': ('ambulance_wait_time_at_hospital', 'Time: wait at hospital'),
    'onset_to_arrival_time': ('onset_to_arrival_time', 'Time: onset to arrival'),
    'arrival_to_scan_time': ('arrival_to_scan_time', 'Time: arrival to scan'),
    'new_afib_diagnosis': ('new_afib_diagnosis', 'New AF diagnosis'),
    'perfusion_imaging_used': ('perfusion_imaging_used', 'Perfusion imaging'),
    'thrombolysis': ('thrombolysis', 'Thrombolysis'),
    'scan_to_thrombolysis_time': ('scan_to_thrombolysis_time', 'Time: scan to thrombolysis'),
    'arrival_to_thrombectomy_referral_time': ('arrival_to_thrombectomy_referral_time', 'Time: arrival to referral'),
    'transfer_used': ('transfer_used', 'Transfer'), 'transfer_time': ('transfer_time', 'Time: transfer'),
    'thrombectomy': ('thrombectomy', 'Thrombectomy'),
    'arrival_to_thrombectomy_time': ('arrival_to_thrombectomy_time', 'Time: arrival to thrombectomy'),
    'thrombolysis_induced_haemorrhage': ('thrombolysis_induced_haemorrhage', 'Haemorrhage after treatment'),
    'Thrombolysis_NIHSS_24_hr': ('Thrombolysis_NIHSS_24_hr', 'Severity at 24 hours'),
    'discharge_disability': ('discharge_disability', 'Discharge disability'),
    'home': ('discharge_destination', 'Home or community team'), 'length_of_stay': ('length_of_stay', 'Length of stay')}
LABELS = {name: label for name, (_, label) in VARIABLES.items()}
WHEN = {name: ORDER_OF[field] for name, (field, _) in VARIABLES.items()}

# Times are very uneven, so they are analysed on a log scale.
LOG_SCALE = [n for n in VARIABLES if n.endswith('_time') or n in ('ambulance_wait_time_at_hospital', 'length_of_stay')]

# Fields that exist only for some patients: {name: when it applies}. See prepare() for how the rest are handled.
APPLIES = {
    'onset_to_arrival_time': lambda d: d['onset_known'] == 1,
    'scan_to_thrombolysis_time': lambda d: d['thrombolysis'] == 1,
    'arrival_to_thrombectomy_referral_time': lambda d: d['transfer_used'] == 1,
    'transfer_time': lambda d: d['transfer_used'] == 1,
    'arrival_to_thrombectomy_time': lambda d: d['thrombectomy'] == 1,
    'Thrombolysis_NIHSS_24_hr': lambda d: (d['thrombolysis'] == 1) | (d['thrombectomy'] == 1)}

# Every field that is not used, with the reason
LEFT_OUT = {
    'nihss_complete': 'The same for every patient',
    'death': 'Duplicate: exactly the same as a discharge disability of 6',
    'stroke_unit_death': 'Duplicate: exactly the same as a discharge disability of 6',
    'atrial_fibrillation': 'Duplicate: any atrial fibrillation, less new diagnoses',
    'afib_doac_anticoagulant': 'Near-duplicate: most anticoagulant use that is not a vitamin K anticoagulant',
    'afib_heparin_anticoagulant': 'Used by about 1 in 1,000 patients',
    'thrombectomy_centre_dynamic': 'Near-duplicate of thrombectomy centre',
    'arrival_to_thrombolysis_time': 'Sum: arrival to scan + scan to thrombolysis',
    'onset_to_thrombolysis_time': 'Sum: onset to arrival + arrival to thrombolysis',
    'onset_to_thrombectomy_time': 'Sum: onset to arrival + arrival to thrombectomy',
    'ai_aspects': 'Recorded only for some thrombectomy patients',
    'aspects_score': 'Not recorded for more than half of patients, and hardly at all before 2025',
    'needs_assistance_on_discharge': 'Not recorded for about 1 in 5 survivors, and does not apply to patients who died',
    'stroke_team': 'A category with over 100 values and no order, which most methods cannot use',
    'MT_transfer_unit': 'A category with no order; fixed by the stroke team'}

ITEMS = [n for n in VARIABLES if n.startswith('nihss_arrival_')]
AMBULANCE_TIMES = ['call_to_ambulance_arrival_time', 'ambulance_on_scene_time', 'ambulance_travel_to_hospital_time',
                   'ambulance_wait_time_at_hospital']
MAIN = [n for n in VARIABLES if n not in ITEMS + AMBULANCE_TIMES]
_sets = {'main': ('Main: October 2024 to December 2025', MAIN),
         'all_years': ('All years: 2020 to 2025, without LVO', [n for n in MAIN if n != 'lvo']),
         'ambulance': ('Ambulance: arrivals with ambulance times, from October 2024',
                       [n for n in VARIABLES if n not in ITEMS + ['arrive_by_ambulance']]),
         'nihss_items': ('NIHSS items: in place of the total, from October 2024',
                         [n for n in VARIABLES if n not in AMBULANCE_TIMES + ['stroke_severity']])}
# Variables are kept in time order, by the earliest point at which each can arise
POPULATIONS = {k: {'label': label, 'variables': sorted(v, key=lambda n: WHEN[n][0] if np.isfinite(WHEN[n][0]) else np.inf)}
               for k, (label, v) in _sets.items()}
assert not set(LEFT_OUT) & {field for field, _ in VARIABLES.values()}


def load_admissions(population):
    """Admissions in the study period, with recoded variables, before removing those with missing values."""
    data = pd.read_csv(DATA_FILE, low_memory=False)
    assert set(data.columns) == set(EVENT_ORDER['field']), 'A field is missing from the data or from the event order'
    if population != 'all_years':                          # LVO was not recorded before October 2024
        data = data[(data['year'] > 2024) | ((data['year'] == 2024) & (data['month'] >= 10))].copy()
        # LVO applies only to ischaemic stroke. Haemorrhages are coded 'no LVO'; an unrecorded LVO in an
        # ischaemic stroke is left missing, never assumed to be 'no'.
        assert data.loc[data['infarction'] == 0, 'lvo'].isna().all()
        data.loc[data['infarction'] == 0, 'lvo'] = 0
    if population == 'ambulance':
        data = data[data['arrive_by_ambulance'] == 1].copy()
    data['white'] = (data['ethnicity'] == 'White').astype(int)
    data['winter'] = data['month'].isin([12, 1, 2]).astype(int)
    data['weekend'] = data['weekday'].isin([5, 6]).astype(int)
    data['night'] = data['arrival_time_3_hour_period'].isin([20, 0, 4]).astype(int)          # 8 pm to 6 am
    data['home'] = data['discharge_destination'].map(
        {'home': 1, 'community_team_or_esd': 1, 'died': 0, 'care_home': 0, 'non_ssnap_hospital_team': 0, 'somewhere_else': 0})
    data['stroke_severity'] = data['stroke_severity'].fillna(data[ITEMS].sum(axis=1, min_count=len(ITEMS)))
    data[LOG_SCALE] = data[LOG_SCALE].where(data[LOG_SCALE] >= 0)          # negative times are errors: treat as missing
    return data


def is_missing(data, names):
    """True where a value should exist but was not recorded."""
    missing = data[names].isna()
    for name in set(names) & set(APPLIES):
        missing[name] &= APPLIES[name](data)
    return missing


def prepare(population):
    """Return two tables for patients with no missing values: numbers for linear methods, and bands for category methods.

    Where a field does not apply (such as time to thrombolysis in an untreated patient), the linear methods are given the
    average of the patients in whom it does apply, so it carries no information; the yes/no treatment variable
    carries that. The category methods are given a separate 'does not apply' band."""
    names, data = POPULATIONS[population]['variables'], load_admissions(population)
    data = data[~is_missing(data, names).any(axis=1)].reset_index(drop=True)
    numbers, bands = data[names].astype(float), pd.DataFrame(index=data.index)
    assert numbers['discharge_disability'].between(0, 6).all() and numbers['prior_disability'].between(0, 5).all()
    for name in names:
        values = numbers[name]
        applies = APPLIES[name](data) if name in APPLIES else pd.Series(True, index=data.index)
        values = values.where(applies)
        if name in LOG_SCALE:
            assert (values.dropna() >= 0).all(), f'{name} has negative values'
            values = np.log1p(values)
        cuts = ([60, 70, 80, 90] if name == 'age' else [5, 11, 21] if name in ('stroke_severity', 'Thrombolysis_NIHSS_24_hr')
                else np.unique(values.quantile([0.25, 0.5, 0.75])) if name in LOG_SCALE else None)
        banded = values if cuts is None else pd.Series(np.digitize(values, cuts), index=data.index, dtype=float)
        bands[name] = banded.where(applies, -1.0)                          # -1: does not apply
        numbers[name] = values.fillna(values.mean())
    assert numbers.notna().all().all() and bands.notna().all().all() and (numbers.std() > 0).all()
    return numbers, bands


def patient_groups(n_patients):
    """Shuffle the patients and split them into five groups that do not overlap."""
    return np.array_split(np.random.default_rng(SEED).permutation(n_patients), N_GROUPS)


def times(names):
    """Earliest and latest point at which each variable can arise, as two arrays."""
    return tuple(np.array([WHEN[n][k] for n in names], dtype=float) for k in (0, 1))


def ruled_out(names):
    """True in row i, column j if the time order rules out 'i causes j'."""
    earliest, latest = times(names)
    return earliest[:, None] > latest[None, :]


def labels(names):
    return [LABELS[n] for n in names]
