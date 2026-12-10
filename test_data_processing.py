"""CSE 163 Final Project - Jason Lee. Tests for data_processing.py."""

import pandas as pd

from data_processing import (CRAWLER_FILE, SOURCE_FILE, EXCERPT_FOLDER,
                             has_root_disallow, load_crawlers,
                             load_site_rules, parse_robots)


def test_case_and_comments() -> None:
    """Check that case and comments do not change a root rule."""
    text = '# Comment\nUser-Agent: GPTBot\nDisallow: / # full site\n'
    groups = parse_robots(text)
    assert has_root_disallow(groups, 'gptbot')
    assert not has_root_disallow(groups, 'Googlebot')


def test_grouped_agents() -> None:
    """Two agent names in one group share the same directives."""
    text = ('User-agent: GPTBot\nUser-agent: ClaudeBot\n'
            'Disallow: /\nUser-agent: *\nAllow: /\n')
    groups = parse_robots(text)
    assert has_root_disallow(groups, 'ClaudeBot')
    assert not has_root_disallow(groups, 'Googlebot')


def test_partial_and_empty_rules() -> None:
    """An empty or partial disallow is not a full-site root rule."""
    text = 'User-agent: *\nDisallow:\nDisallow: /private/\n'
    groups = parse_robots(text)
    assert not has_root_disallow(groups, 'GPTBot')


def test_real_data() -> None:
    """The checked-in crawler and website tables load."""
    crawlers = load_crawlers(CRAWLER_FILE)
    sites = load_site_rules(SOURCE_FILE, EXCERPT_FOLDER)
    assert isinstance(crawlers, pd.DataFrame)
    assert len(crawlers) == 10
    assert len(sites) == 14


def main() -> None:
    """Run tests with assert statements, like in CSE 163 practice files."""
    test_case_and_comments()
    test_grouped_agents()
    test_partial_and_empty_rules()
    test_real_data()
    print('test_data_processing.py: all tests passed')


if __name__ == '__main__':
    main()
