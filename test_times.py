import pytest 
from times import time_range, compute_overlap_time



def test_time_range():
    large = time_range(
        "2010-01-12 10:00:00",
        "2010-01-12 12:00:00"
    )

    expected = [
        ("2010-01-12 10:00:00", "2010-01-12 12:00:00")
    ]

    assert large == expected


def test_short_time_range():
    short = time_range(
        "2010-01-12 10:30:00",
        "2010-01-12 10:45:00",
        2,
        60
    )

    expected = [
        ("2010-01-12 10:30:00", "2010-01-12 10:37:00"),
        ("2010-01-12 10:38:00", "2010-01-12 10:45:00")
    ]

    assert short == expected


def test_compute_overlap_time():
    large = time_range(
        "2010-01-12 10:00:00",
        "2010-01-12 12:00:00"
    )

    short = time_range(
        "2010-01-12 10:30:00",
        "2010-01-12 10:45:00",
        2,
        60
    )

    result = compute_overlap_time(large, short)

    expected = [
        ("2010-01-12 10:30:00", "2010-01-12 10:37:00"),
        ("2010-01-12 10:38:00", "2010-01-12 10:45:00")
    ]

    assert result == expected


def test_compute_overlap_time_no_overlap():
    range1 = [
        ("2010-01-12 10:00:00", "2010-01-12 11:00:00")
    ]

    range2 = [
        ("2010-01-12 12:00:00", "2010-01-12 13:00:00")
    ]

    expected = []

    assert compute_overlap_time(range1, range2) == expected


def test_compute_overlap_time_multiple_intervals():
    range1 = [
        ("2010-01-12 10:00:00", "2010-01-12 11:00:00"),
        ("2010-01-12 12:00:00", "2010-01-12 13:00:00")
    ]

    range2 = [
        ("2010-01-12 10:30:00", "2010-01-12 11:30:00"),
        ("2010-01-12 12:15:00", "2010-01-12 12:45:00")
    ]

    expected = [
        ("2010-01-12 10:30:00", "2010-01-12 11:00:00"),
        ("2010-01-12 12:15:00", "2010-01-12 12:45:00")
    ]

    assert compute_overlap_time(range1, range2) == expected


def test_compute_overlap_time_exact_boundary():
    range1 = [
        ("2010-01-12 10:00:00", "2010-01-12 11:00:00")
    ]

    range2 = [
        ("2010-01-12 11:00:00", "2010-01-12 12:00:00")
    ]

    expected = []

    assert compute_overlap_time(range1, range2) == expected

def test_time_range_backwards():
    with pytest.raises(ValueError, match="end_time must not be before start_time"):
        time_range(
            "2010-01-12 12:00:00",
            "2010-01-12 10:00:00"
        )
