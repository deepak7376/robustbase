import pytest

from robustbase.stats.Qn import Qn


def test_Qn():
    x1 = [x for x in range(1, 201)]
    outlier = [x for x in range(501, 516)]
    x2 = x1 + outlier

    assert Qn(x2, finite_corr=True) == 68.28773488650255
    assert Qn(x2, finite_corr=False) == 68.79334
    assert Qn(x2, constant=1, finite_corr=True) == 30.772161687186276
    assert Qn(x2, constant=1, finite_corr=False) == 31


def test_Qn_ties():
    # Reference values from R robustbase 0.99.7 (GitHub issue #22)
    assert Qn([0, 0, 1, 3, 7]) == pytest.approx(1.8729764, abs=1e-6)
    assert Qn([0, 0, 1, 3, 7], finite_corr=False) == pytest.approx(2.21914)
    assert Qn([0, 0, 0, 1, 2]) == 0
    assert Qn([1, 1, 1, 1, 1, 1, 2, 3]) == 0


def test_Qn_all_equal():
    assert Qn([5, 5]) == 0


def test_Qn_no_ties_unchanged():
    assert Qn(range(1, 11)) == pytest.approx(3.196183, abs=1e-6)


if __name__ == "__main__":
    test_Qn()
    test_Qn_ties()
    test_Qn_all_equal()
    test_Qn_no_ties_unchanged()
    print("Qn tests passed!!!")
