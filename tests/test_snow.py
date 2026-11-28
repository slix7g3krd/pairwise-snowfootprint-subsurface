import pytest
import graphics.snow as mod

CASES = [
    ("footprint_orient_reproject", (1,)),
    ("tessellation_fence", (1,)),
    ("compaction_scatter_param", (1,)),
    ("ringbuffer_distance_evict", (1,)),
    ("lighting_time_align", (1,)),
    ("footprint_normal_rebuild", (1,)),
    ("load_snow", (1,)),
    ("stamp_footprint", (1,)),
    ("shade_snow", (1,)),
    ("present_snow", (1,)),
    ("validate_snow", (1,)),
    ("metrics_snow", (1,)),
    ("audit_snow", (1,)),
    ("fallback_snow", (1,)),
    ("determinism_snow", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
