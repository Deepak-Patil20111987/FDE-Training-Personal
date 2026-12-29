import pytest

from sdc.integrations.settlement_batch import read_response, write_batch

ROW = {"break_id": "B-1", "trade_id": "T-1", "action": "resend", "approved_by": "a1"}


def test_round_trip(tmp_path):
    path = write_batch([ROW], tmp_path)
    assert read_response(path) == [ROW]


def test_refuses_unapproved_rows(tmp_path):
    with pytest.raises(ValueError, match="approver"):
        write_batch([{**ROW, "approved_by": ""}], tmp_path)
