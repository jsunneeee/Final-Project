"""
CSE 163 Final Project
Jason Lee

Compare selected robots.txt excerpts for GPTBot and Googlebot.
"""

import matplotlib.pyplot as plt
import pandas as pd

from data_processing import (CRAWLER_FILE, SOURCE_FILE, EXCERPT_FOLDER,
                             load_crawlers, load_site_rules)


def provider_category_table(data: pd.DataFrame) -> pd.DataFrame:
    """Count the documented crawler categories for each provider."""
    providers = sorted(data['provider'].unique())
    categories = sorted(data['category'].unique())
    rows = []
    for provider in providers:
        row = {'provider': provider}
        for category in categories:
            selected = data[(data['provider'] == provider) &
                            (data['category'] == category)]
            row[category] = len(selected)
        rows.append(row)
    return pd.DataFrame(rows).set_index('provider')


def paired_counts(sites: pd.DataFrame) -> tuple:
    """Return GPTBot only, Googlebot only, both, and neither counts.

    The counts describe explicit root directives in selected excerpts.
    A missing directive does not prove that a crawler is allowed.
    """
    training = sites['gptbot_root_disallow']
    search = sites['googlebot_root_disallow']
    training_only = (training & ~search).sum()
    search_only = (~training & search).sum()
    both = (training & search).sum()
    neither = (~training & ~search).sum()
    return (int(training_only), int(search_only),
            int(both), int(neither))


def paired_summary(sites: pd.DataFrame) -> pd.Series:
    """Make a summary of the four possible paired observations."""
    training_only, search_only, both, neither = paired_counts(sites)
    return pd.Series({
        'GPTBot only': training_only,
        'Googlebot only': search_only,
        'Both': both,
        'Neither observed': neither
    })


def combinations(total: int, selected: int) -> int:
    """Compute combinations using a loop and integer arithmetic."""
    result = 1
    for number in range(1, selected + 1):
        result = result * (total - number + 1) // number
    return result


def exact_p_value(training_only: int, search_only: int) -> float:
    """Find a two-sided exact p-value for the paired disagreements.

    This value is exploratory because the sites were not sampled randomly.
    """
    different = training_only + search_only
    if different == 0:
        return 1.0
    smaller = min(training_only, search_only)
    probability = 0.0
    for count in range(smaller + 1):
        probability += combinations(different, count) / (2 ** different)
    return min(1.0, probability * 2)


def plot_paired_rules(sites: pd.DataFrame) -> None:
    """Save Figure 3 showing observed rules for both bots per site."""
    counts = paired_summary(sites)
    counts.plot.bar(figsize=(9, 5), color='steelblue')
    plt.title('Figure 3: Paired root directives in selected excerpts')
    plt.xlabel('Explicit Disallow: / found for')
    plt.ylabel('Number of site excerpts')
    plt.xticks(rotation=0)
    plt.ylim(0, len(sites) + 1)
    for index in range(len(counts)):
        plt.text(index, counts.iloc[index] + 0.2,
                 str(counts.iloc[index]), ha='center')
    plt.tight_layout()
    plt.savefig('figures/figure3_paired_rules.png')
    plt.close()


def plot_root_disallows(sites: pd.DataFrame) -> None:
    """Save Figure 4 with overall GPTBot and Googlebot root directives."""
    counts = pd.Series({
        'GPTBot': sites['gptbot_root_disallow'].sum(),
        'Googlebot': sites['googlebot_root_disallow'].sum()
    })
    counts.plot.bar(figsize=(7, 4))
    plt.title('Figure 4: Explicit Disallow: / in selected excerpts')
    plt.xlabel('Crawler token')
    plt.ylabel('Number of site excerpts')
    plt.ylim(0, len(sites))
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig('figures/figure4_robots_excerpts.png')
    plt.close()


def main() -> None:
    """Load the data, print results, and create Figures 3 and 4."""
    crawlers = load_crawlers(CRAWLER_FILE)
    sites = load_site_rules(SOURCE_FILE, EXCERPT_FOLDER)
    plot_paired_rules(sites)
    plot_root_disallows(sites)
    print('Documented crawler categories by provider:')
    print(provider_category_table(crawlers))
    print('\nSelected site observations:')
    print(sites.to_string(index=False))
    print('\nFigure 3 paired counts:')
    print(paired_summary(sites))
    training_only, search_only, both, neither = paired_counts(sites)
    print('\nPaired counts:', training_only, search_only, both, neither)
    print('Exact paired p-value:', exact_p_value(training_only, search_only))
    print('CAUTION: Missing directives are not proof of permission.')
    print('This nonrandom sample cannot support a web-wide conclusion.')


if __name__ == '__main__':
    main()
