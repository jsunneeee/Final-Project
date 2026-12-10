# Robots.txt excerpts and their limits

These files are manually selected, short exerpts, not complete snapshots of
the original sites' robots.txt files. Directive spelling and capitalization are
retained where selected. Sources and the date they were reviewed are listed in
`../robots_sources.csv`. Review was via a web index, whose source may be cached.

The extraction is intended to illustrate how messy, plain-text policy files
can be parsed by Python, not to certify compliance or complete site policy.
A missing `Disallow: /` in an excerpt means not observed in the excerpt,
not affirmative permission. Excerpts may miss relevant groups or exceptions.
Results must not be generalized to the web or used as legal guidance.

For the most reliable update, replace each excerpt with the complete current
robots.txt from its source URL and rerun `analysis.py`. The parser only checks
exact `Disallow: /` values and does not implement the full robots.txt standard
(wildcards, URL precedence and longest matching paths).
