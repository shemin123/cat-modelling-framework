from hazard import calculate_hazard
from vulnerability import calculate_damage_ratio
from exposure import calculate_exposure

def estimate_loss(intensity,asset_value,vulnerability_factor=1.0):
    h=calculate_hazard(intensity)
    d=calculate_damage_ratio(h,vulnerability_factor)
    return d*calculate_exposure(asset_value)
