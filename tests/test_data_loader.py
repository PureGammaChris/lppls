from lppls import data_loader
import pytest


def test_nasdaq_dotcom():
    date, *prices, volume = data_loader.nasdaq_dotcom().iloc[0].tolist()

    assert date == "1994-01-03"
    assert prices == pytest.approx(
        [774.109985, 777.289978, 768.409973, 770.760010, 770.760010],
        rel=0,
        abs=0.0000005,
    )
    assert volume == 253020000
