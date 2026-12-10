"""
CSE 163 Final Project
Jason Lee
Tests for eda.py
"""

import pandas as pd

from eda import (count_automatic, count_categories, count_missing_columns,
                 count_missing_rows, count_providers, load_data,
                 main as eda_main)


def example_data() -> pd.DataFrame:
    """Creates a small dataset whose correct results are easy to check."""
    return pd.DataFrame({
        'provider': ['A', 'A', 'B'],
        'token': ['first', 'second', 'third'],
        'category': ['search', 'training', 'search'],
        'automatic_crawler': [True, True, False],
        'robots_txt_behavior': ['honors', 'honors', 'unknown'],
        'primary_purpose': ['find', 'train', 'find'],
        'source_url': ['site1', 'site2', 'site3'],
        'source_checked': ['2026-08-29'] * 3
    })


def test_load_data() -> None:
    """Checks that the crawler data loads with its expected records."""
    result = load_data('data/crawlers.csv')
    assert len(result) == 10
    assert len(result.columns) == 8
    assert result['token'].is_unique


def test_missing_columns() -> None:
    """Checks that loading a CSV missing a required column fails."""
    raised = False
    try:
        load_data('data/test_inputs/eda_missing_category.csv')
    except ValueError:
        raised = True
    assert raised


def test_duplicate_tokens() -> None:
    """Checks that loading a CSV with repeated tokens fails."""
    raised = False
    try:
        load_data('data/test_inputs/eda_duplicate_tokens.csv')
    except ValueError:
        raised = True
    assert raised


def test_missing_rows() -> None:
    """Counts each incomplete row once, even with two missing cells."""
    data = example_data()
    data.loc[0, 'provider'] = None
    data.loc[0, 'category'] = None
    assert count_missing_rows(data) == 1
    assert count_missing_columns(data)['provider'] == 1
    assert count_missing_columns(data)['category'] == 1
    assert count_missing_columns(data)['token'] == 0


def test_categories() -> None:
    """Checks counts from the original count_categories function."""
    counts = count_categories(example_data(), 'category')
    assert counts['search'] == 2
    assert counts['training'] == 1


def test_missing_category() -> None:
    """Checks that category counts include missing values."""
    data = example_data()
    data.loc[0, 'category'] = None
    counts = count_categories(data, 'category')
    assert counts['search'] == 1
    assert counts.isna().sum() == 0
    assert counts.sum() == 3


def test_providers() -> None:
    """Checks the additional provider summary."""
    counts = count_providers(example_data())
    assert counts['A'] == 2
    assert counts['B'] == 1


def test_automatic() -> None:
    """Checks automatic and nonautomatic crawler counts."""
    counts = count_automatic(example_data())
    assert counts[True] == 2
    assert counts[False] == 1


def test_all_automatic() -> None:
    """Checks that a missing False category has count zero."""
    data = example_data()
    data['automatic_crawler'] = True
    counts = count_automatic(data)
    assert counts[True] == 3
    assert counts[False] == 0


def test_plots() -> None:
    """Checks that the EDA program generates four nonempty images."""
    eda_main()
    images = ['figure1.png', 'figure2.png',
              'figure1_categories.png', 'figure2_automation.png']
    for name in images:
        with open('figures/' + name, 'rb') as image:
            assert len(image.read()) > 0


def main() -> None:
    """Runs all ten EDA tests using simple assert statements."""
    test_load_data()
    test_missing_columns()
    test_duplicate_tokens()
    test_missing_rows()
    test_categories()
    test_missing_category()
    test_providers()
    test_automatic()
    test_all_automatic()
    test_plots()
    print('test_eda.py: all 10 tests passed')


if __name__ == '__main__':
    main()
