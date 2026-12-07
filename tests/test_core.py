import pytest

from ipccar5.core import check_scenario_match


def test_check_scenario_match_passes_when_equal():
    check_scenario_match(requested="ssp585", found="ssp585")


@pytest.mark.parametrize(
    "requested, found",
    [
        ("ssp585", "ssp245"),
        ("ssp585", "SSP585"),  # comparison is case sensitive
    ],
)
def test_check_scenario_match_raises_on_mismatch(requested, found):
    with pytest.raises(ValueError, match="Scenario mismatch"):
        check_scenario_match(requested=requested, found=found)


def test_check_scenario_match_raises_when_missing():
    with pytest.raises(ValueError, match="has no scenario"):
        check_scenario_match(requested="ssp585", found=None)
