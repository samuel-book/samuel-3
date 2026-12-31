"""Load the 16 features from the cleaned national audit data (cleaned_data.csv).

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
    'male': ('male', 'Male'),
    'age': ('age', 'Age'),
    'diabetes': ('diabetes', 'Diabetes'),
    'hypertension': ('hypertension', 'Hypertension'),
    'any_afib_diagnosis': ('any_afib_diagnosis', 'Atrial fibrillation'),
    'congestive_heart_failure': ('congestive_heart_failure', 'Heart failure'),
    'prior_disability': ('prior_disability', 'Prior disability'),
    'afib_anticoagulant': ('afib_anticoagulant', 'Anticoagulant'),
    'infarction': ('infarction', 'Ischaemic stroke'),
    'onset_during_sleep': ('onset_during_sleep', 'Onset in sleep'),
    'stroke_severity': ('stroke_severity', 'Stroke severity'),
    'onset_known': ('onset_known', 'Onset known'),
    'arrive_by_ambulance': ('arrive_by_ambulance', 'Ambulance'),
    'thrombolysis': ('thrombolysis', 'Thrombolysis'),
    'thrombectomy': ('thrombectomy', 'Thrombectomy'),
    'discharge_disability': ('discharge_disability', 'Discharge disability'),
}
LABELS = {name: label for name, (_, label) in VARIABLES.items()}
WHEN = {name: ORDER_OF[field] for name, (field, _) in VARIABLES.items()}

ITEMS = [f for f in EVENT_ORDER['field'] if f.startswith('nihss_arrival_')]       # the 15 parts of the severity score
assert len(ITEMS) == 15

# LVO was in the simulation study but is left out here, because it was not recorded before October 2024.
POPULATIONS = {'all_years': {'label': 'All years: 2020 to 2025, 16 features',
                             'variables': sorted(VARIABLES, key=lambda n: WHEN[n][0] if np.isfinite(WHEN[n][0]) else np.inf)}}


def load_admissions(population='all_years'):
    """All admissions, before removing those with missing values."""
    data = pd.read_csv(DATA_FILE, low_memory=False)
    assert set(data.columns) == set(EVENT_ORDER['field']), 'A field is missing from the data or from the event order'
    data['stroke_severity'] = data['stroke_severity'].fillna(data[ITEMS].sum(axis=1, min_count=len(ITEMS)))
    return data


def prepare(population='all_years'):
    """Return two tables for patients with no missing values: numbers for linear methods, and bands for category methods."""
    names, data = POPULATIONS[population]['variables'], load_admissions(population)
    numbers = data[names].dropna().reset_index(drop=True).astype(float)
    assert numbers['discharge_disability'].between(0, 6).all() and numbers['prior_disability'].between(0, 5).all()
    bands = numbers.copy()
    bands['age'] = np.digitize(numbers['age'], [60, 70, 80, 90]).astype(float)
    bands['stroke_severity'] = np.digitize(numbers['stroke_severity'], [5, 11, 21]).astype(float)
    assert (numbers.std() > 0).all()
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
