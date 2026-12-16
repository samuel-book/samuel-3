"""Convert modelled driving times to Google Maps times (Tuesday, 11am), in minutes."""
import numpy as np


def calibrate_time(modelled_minutes, london_ends=0):
    """
    modelled_minutes : number or array of modelled driving times (minutes)
    london_ends      : how many ends of the trip are in London (0, 1 or 2)

    Fitted on 100 LSOA-to-hospital routes of up to about 3 modelled hours.
    Do not use for a hospital to itself: that time should stay 0.
    """
    t = np.asarray(modelled_minutes, dtype=float)
    ends = np.asarray(london_ends, dtype=float)
    short = np.minimum(t, 30)
    return 4.29 + 1.158 * t + 0.184 * short + 8.256 * ends * short / 30


if __name__ == '__main__':
    print(calibrate_time([10, 30, 60]).round(1))                  # outside London
    print(calibrate_time([10, 30, 60], london_ends=1).round(1))   # one end in London
