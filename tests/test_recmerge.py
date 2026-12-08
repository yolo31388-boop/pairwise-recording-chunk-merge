import pytest
import web.recmerge as mod

CASES = [
    ("rmg_chunk_append", (1,)),
    ("rmg_order_concat", (1,)),
    ("rmg_channel_switch", (1,)),
    ("rmg_continuous_pts", (1,)),
    ("rmg_async_transcode", (1,)),
    ("rmg_chunk_retry", (1,)),
    ("load_recmerge", (1,)),
    ("build_recmerge", (1,)),
    ("render_recmerge", (1,)),
    ("validate_recmerge", (1,)),
    ("metrics_recmerge", (1,)),
    ("audit_recmerge", (1,)),
    ("fallback_recmerge", (1,)),
    ("determinism_recmerge", (1,)),
    ("replay_recmerge", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
