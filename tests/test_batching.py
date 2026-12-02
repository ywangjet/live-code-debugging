import pytest

from ticket_tools.batching import chunk


def test_chunk_exact_multiple():
    assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]


def test_chunk_keeps_the_remainder():
    assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]


def test_chunk_smaller_than_one_batch():
    assert chunk([1, 2], 5) == [[1, 2]]


def test_chunk_empty():
    assert chunk([], 3) == []


def test_chunk_rejects_non_positive_size():
    with pytest.raises(ValueError):
        chunk([1], 0)
