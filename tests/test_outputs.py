import json
import re
from collections import Counter
from pathlib import Path


def expected_report():
    paths = Counter()
    ips = set()
    total = 0

    with open("/app/access.log") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            total += 1
            parts = line.split()
            ips.add(parts[0])

            match = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if match:
                paths[match.group(1)] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": min(paths, key=lambda path: (-paths[path], path)),
    }


def test_report_matches_expected():
    """The report contains the correct summary of the access log."""
    report_path = Path("/app/out.json")

    assert report_path.exists(), "no out.json found"

    with report_path.open() as f:
        actual = json.load(f)

    assert actual == expected_report()