def test_import_from_stats():
    from robustbase.stats import Qn, Sn, covComed, iqr, mad

    for fn in (Qn, Sn, covComed, iqr, mad):
        assert callable(fn)
