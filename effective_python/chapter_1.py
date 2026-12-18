"""item 2.1-----PEP 8 function style-------------"""


def avg_latency(latencies: list[float | int]) -> float | None:
    if not latencies:
        return None
    return sum(latencies) / len(latencies)


"""item 2.2-----Class Name in PEP 8 way-------------"""
MAX_USERS = 500


class LoadProfile:
    def __init__(self, users: int, ramp: int):
        self.users = min(users, MAX_USERS)
        self._ramp = ramp

    @classmethod
    def from_dict(cls, data: dict) -> "LoadProfile":
        return cls(data.get("users", 0), data.get("ramp", 0))

    def ramp_seconds(self) -> int:
        return self._ramp


"""item 2.3-------Order of imports-------------"""
# from loadtest import metrics
# from loadtest.report import render

"""item 2.4-------Parentheses instead of backslashes-------------"""


def total_latency(dns, connect, tls, server, transfer):
    return (dns
            + connect
            + tls
            + server
            + transfer
            )


"""item 3.1-------Remove the global counter-------------"""


def count_server_errors(statuses: list[int]) -> int:
    return sum(1 for status in statuses if status >= 500)


"""item 3.2-------Every path assigns or raises-------------"""
PROD_URL = "https://api.example.com"
STAGING_URL = "https://staging.example.com"


def pick_url(env):
    if env == "prod":
        return PROD_URL
    if env == "staging":
        return STAGING_URL
    raise ValueError(f"unknown environment {env!r}; expected 'prod' or 'staging'")


"""item 3.3-------Guard the division-------------"""


def error_rate(errors: int, total: int) -> float:
    if not total:
        return 0.0
    return errors / total


"""item 3.4-------raise, not assert-------------"""


def validate_users(n) -> int:
    if type(n) is not int:
        raise ValueError(f"users must be an int, got {n!r}")
    if n <= 0:
        raise ValueError(f"Expected a positive int, got {n!r}!")
    return n


"""item 3.5-------Handle a value that may be None-------------"""
USERS = {"ana": "Ana", "raj": "Raj"}


def find_user(name: str | None) -> str | None:
    return USERS.get(name, None)


def greet(name: str) -> str:
    user = find_user(name)
    if user is None:
        return "Unknown user"
    return "Hello, " + name.upper()


LIMITS = {"login": 300, "checkout": 800}  # SLA in ms per endpoint


def find_limit(endpoint: str) -> int | None:
    return LIMITS.get(endpoint)


def check(endpoint: str, p95: int) -> str:
    if type(endpoint) is not str:
        return "No valid endpoint"
    limit = find_limit(endpoint)
    if limit is None:
        return f"no SLA for {endpoint}"
    if p95 > limit:
        return f"FAIL (limit {limit} ms)"
    return "PASS"


"""Item 4.1-------Helper functions over complex expressions-------"""


def get_first_int(values: dict, key: str, default=0):
    found = values.get(key, [""])
    if found[0]:
        return int(found[0])
    return default


"""Item 4.2-------Helper functions-The or-default trap-------"""


def get_retries(config):
    return config.get("retries", 3)


"""Item 4.3-------Helper functions-Name the pieces of a condition-------"""


def is_regression(latencies: list, sla_ms: int, error_rate: float | int):
    latency = int(len(latencies) * 0.95) - 1
    p_95 = sorted(latencies)[latency]
    over_sla = p_95 > sla_ms * 1.1
    stable = error_rate < 0.01
    return over_sla and stable


"""Item 4.4-------Helper functions-One helper for repeated parsing---------"""


def env_int(env: dict, name: str, default: int) -> int:
    found: str | int = env.get(name, default)
    if found:
        return int(found)
    return default


"""Item 5.1--------Unpacking over indexing-Rank results with enumerate------"""


def format_ranking(results: list) -> list:
    return [
        f"#{index}: {endpoint} = {duration} ms"
        for index, (endpoint, duration) in enumerate(results, 1)
    ]


"""Item 5.2--------Unpacking over indexing-Swap without a temp variable-----"""


def bubble_sort(a: list[int]):
    for _ in range(len(a)):
        for i in range(1, len(a)):
            if a[i] < a[i - 1]:
                a[i - 1], a[i] = a[i], a[i - 1]
    return a


"""Item 5.3----Unpacking over indexing-----Parse host and port---------------"""


def parse_endpoint(text: str) -> tuple:
    if ":" in text:
        host, port = text.rsplit(":", 1)
        return host, int(port)
    return text, 80


"""Item 5.4 · Unpacking over indexing---Iterate a dict correctly-------"""


def slow_endpoints(latencies, threshold):
    result = []
    for name, ms in latencies.items():
        if ms > threshold:
            result.append(name)
    return sorted(result)


def main():
    ...

if __name__ == "__main__":
    main()
