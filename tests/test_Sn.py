import pytest

from robustbase.stats.Sn import Sn


def test_Sn():
    x1 = [x for x in range(1, 201)]
    outlier = [x for x in range(501, 516)]
    x2 = x1 + outlier

    assert Sn(x2, finite_corr=True) == 73.05440915460066  # 73.05440915460065
    assert Sn(x2, finite_corr=False) == 72.74860000000001  # 72.7486
    assert Sn(x2, constant=1, finite_corr=True) == 61.25642223260159
    assert Sn(x2, constant=1, finite_corr=False) == 61.0


def test_Sn_even_n():
    # R robustbase: Sn = c * LOMED_i HIMED_j |x_i - x_j|
    assert Sn(range(1, 11)) == pytest.approx(3.5778)
    assert Sn([0, 0, 1, 3, 7, 9], finite_corr=False) == pytest.approx(3.5778)
    assert Sn([1.5, 2, 4, 8, 16, 32, 64, 128], finite_corr=False) == pytest.approx(
        17.2927, abs=1e-4
    )


def test_Sn_odd_n_unchanged():
    assert Sn(range(1, 12), finite_corr=False) == pytest.approx(3.5778)


if __name__ == "__main__":
    test_Sn()
    test_Sn_even_n()
    test_Sn_odd_n_unchanged()
    print("Sn tests passed!!!")
