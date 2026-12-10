"""CSE 163 Final Project - Jason Lee.

Load crawler records and process selected robots.txt excerpts.
"""

import pandas as pd

CRAWLER_FILE = 'data/crawlers.csv'
SOURCE_FILE = 'data/robots_sources.csv'
EXCERPT_FOLDER = 'data/robots_excerpts/'


def load_crawlers(file_name: str) -> pd.DataFrame:
    """Load a reference table of documented crawler tokens."""
    data = pd.read_csv(file_name)
    required = ['provider', 'token', 'category', 'automatic_crawler',
                'robots_txt_behavior', 'primary_purpose', 'source_url',
                'source_checked']
    for column in required:
        assert column in data.columns
    assert len(data['token']) == data['token'].nunique()
    return data


def parse_robots(text: str) -> list:
    """Extract groups of user-agents and their allow/disallow rules.

    Each returned item is a dictionary with 'agents' and 'rules'.
    This is a small parser, not a full implementation of robots.txt.
    """
    groups = []
    agents = []
    rules = []
    for raw_line in text.splitlines():
        line = raw_line.split('#')[0].strip()
        parts = line.split(':', 1)
        if len(parts) != 2:
            continue
        field = parts[0].strip().lower()
        value = parts[1].strip().lower()
        if field == 'user-agent':
            if len(rules) > 0:
                groups.append({'agents': agents, 'rules': rules})
                agents = []
                rules = []
            agents.append(value)
        elif field == 'allow' or field == 'disallow':
            if len(agents) > 0:
                rules.append((field, value))
    if len(agents) > 0:
        groups.append({'agents': agents, 'rules': rules})
    return groups


def has_root_disallow(groups: list, token: str) -> bool:
    """Check if a group for token explicitly contains Disallow: /.

    When a named user-agent group exists, it takes priority over '*'.
    This intentionally does not determine actual access for other URLs.
    """
    name = token.lower()
    matching_groups = []
    for group in groups:
        if name in group['agents']:
            matching_groups.append(group)
    if len(matching_groups) == 0:
        for group in groups:
            if '*' in group['agents']:
                matching_groups.append(group)
    for group in matching_groups:
        if ('disallow', '/') in group['rules']:
            return True
    return False


def load_site_rules(source_file: str, folder: str) -> pd.DataFrame:
    """Read policy excerpts and build a site-level paired comparison.

    A False value means a root disallow was not observed in the excerpt.
    It does NOT mean that a crawler is permitted by the complete policy.
    """
    sources = pd.read_csv(source_file)
    rows = []
    for index in range(len(sources)):
        site = sources.iloc[index]
        with open(folder + site['file'], encoding='utf-8') as file:
            text = file.read()
        groups = parse_robots(text)
        rows.append({
            'site': site['site'],
            'gptbot_root_disallow': has_root_disallow(groups, 'GPTBot'),
            'googlebot_root_disallow': has_root_disallow(groups, 'Googlebot'),
            'source_url': site['source_url']
        })
    return pd.DataFrame(rows)


def main() -> None:
    """Print information about the loaded files."""
    crawlers = load_crawlers(CRAWLER_FILE)
    sites = load_site_rules(SOURCE_FILE, EXCERPT_FOLDER)
    print('Crawler records:', len(crawlers))
    print('Reviewed site excerpts:', len(sites))
    print(sites.to_string(index=False))


if __name__ == '__main__':
    main()
