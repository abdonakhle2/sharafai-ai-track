from collections import Counter
from urllib.parse import urlparse


def extract_top_domains(file_path: str) -> list[tuple[str, int]]:
    """
    Stream-process a large URL file (~1,000,000 lines) in O(N) time and O(U) space
    (where U is the number of unique domains), normalizing scheme, ports, and
    common prefixes ('www.', 'm.').
    """
    domain_counts: Counter[str] = Counter()

    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue

            # Ensure urlparse treats strings without scheme as having a netloc
            if "://" not in line:
                line = "http://" + line

            try:
                parsed = urlparse(line)
                host = (parsed.hostname or "").lower().strip(".")
                if not host or "." not in host:
                    continue

                # Normalize common mobile/web prefixes
                for prefix in ("www.", "m."):
                    if host.startswith(prefix):
                        host = host[len(prefix):]

                if host:
                    domain_counts[host] += 1
            except ValueError:
                # Skip malformed URLs (e.g., invalid IPv6 brackets)
                continue

    return domain_counts.most_common()


if __name__ == "__main__":
    results = extract_top_domains("battle_urls_sample.txt")
    for domain, count in results:
        print(f"{domain}: {count}")
