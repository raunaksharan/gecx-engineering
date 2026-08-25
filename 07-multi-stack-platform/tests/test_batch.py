from app.batch import bounded_batches


def test_batches_are_bounded():
    result = list(bounded_batches(range(7), 3))
    assert result == [[0, 1, 2], [3, 4, 5], [6]]
