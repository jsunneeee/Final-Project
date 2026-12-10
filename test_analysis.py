"""CSE 163 Final Project - Jason Lee. Tests for analysis.py."""

import pandas as pd

from analysis import (combinations, exact_p_value, paired_counts,
                      paired_summary, provider_category_table)


def test_provider_table() -> None:
    """Check documented category counts for two example providers."""
    data = pd.DataFrame({
        'provider': ['A', 'A', 'B'],
        'category': ['search', 'training', 'search']
    })
    table = provider_category_table(data)
    assert table.loc['A', 'search'] == 1
    assert table.loc['B', 'search'] == 1
    assert table.loc['B', 'training'] == 0


def test_paired_counts() -> None:
    """Check that sites are counted in the four correct groups."""
    sites = pd.DataFrame({
        'gptbot_root_disallow': [True, False, True, False],
        'googlebot_root_disallow': [False, True, True, False]
    })
    assert paired_counts(sites) == (1, 1, 1, 1)


def test_paired_summary() -> None:
    """Test the summary used to produce Figure 3."""
    sites = pd.DataFrame({
        'gptbot_root_disallow': [True, True, False, False],
        'googlebot_root_disallow': [False, False, True, False]
    })
    summary = paired_summary(sites)
    assert summary['GPTBot only'] == 2
    assert summary['Googlebot only'] == 1
    assert summary['Both'] == 0
    assert summary['Neither observed'] == 1
    assert summary.sum() == len(sites)


def test_exact_p_value() -> None:
    """Check the paired calculation with small known examples."""
    assert combinations(4, 2) == 6
    assert exact_p_value(0, 0) == 1.0
    assert exact_p_value(1, 1) == 1.0
    assert exact_p_value(4, 0) == 0.125
    assert exact_p_value(5, 0) == 0.0625


def main() -> None:
    """Run all four analysis tests."""
    test_provider_table()
    test_paired_counts()
    test_paired_summary()
    test_exact_p_value()
    print('test_analysis.py: all 4 tests passed')


if __name__ == '__main__':
    main()
