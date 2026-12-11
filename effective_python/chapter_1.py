"""item 2.1-----PEP 8 function style-------------"""

from curses import error


def avg_latency(latencies: list[float]) -> float | None:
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
    return dns + connect + tls + server + transfer


"""item 3.1-------Remove the global counter-------------"""


def count_server_errors(statuses):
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
    return USERS.get(name)


def greet(name: str) -> str:
    user = find_user(name)
    if user is None:
        return "Unknown user"
    return "Hello, " + name.upper()


LIMITS = {"login": 300, "checkout": 800}  # SLA in ms per endpoint


def find_limit(endpoint: str) -> int | None:
    return LIMITS.get(endpoint)


def check(endpoint: str, p95: int) -> str:
    limit = find_limit(endpoint)
    if limit is None:
        return f"no SLA for {endpoint}"
    if p95 > limit:
        return f"FAIL (limit {limit} ms)"
    return "PASS"


def main():
    # ---Item 2.2 Checks: run this file. It prints "All checks passed" when your code is right. ---
    assert avg_latency([100, 200]) == 150
    assert avg_latency([150, 200, 175]) == 175.0
    assert avg_latency([120]) == 120
    assert avg_latency([]) is None
    print("All checks passed")

    # --- Item 2.2 Checks: prints "All checks passed" when your code is right ---
    p = LoadProfile.from_dict({"users": 800, "ramp": 60})
    assert p.users == 500
    assert p.ramp_seconds() == 60
    assert p._ramp == 60
    assert MAX_USERS == 500
    print("All checks passed")

    # --- Item 2.4 Checks: prints "All checks passed" when your code is right ---
    assert total_latency(1, 2, 3, 4, 5) == 15
    print("All checks passed")

    # --- Item 3.1 Checks: prints "All checks passed" when your code is right ---
    assert count_server_errors([200, 500, 503, 404]) == 2
    assert count_server_errors([]) == 0
    assert count_server_errors([200, 201]) == 0
    print("All checks passed")

    # --- Item 3.2 Checks: prints "All checks passed" when your code is right ---
    assert pick_url("prod") == PROD_URL
    assert pick_url("staging") == STAGING_URL
    try:
        pick_url("dev")
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for an unknown environment")
    print("All checks passed")

    # --- Item 3.3 Checks: prints "All checks passed" when your code is right ---
    assert error_rate(5, 100) == 0.05
    assert error_rate(0, 0) == 0.0
    assert error_rate(3, 0) == 0.0
    print("All checks passed")

    # --- Item 3.4 Checks: prints "All checks passed" when your code is right ---
    assert validate_users(50) == 50
    for bad in (0, -5):
        try:
            validate_users(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"expected ValueError for {bad}")

    bad_inputs = [2.5, True, "50", None, float("nan")]
    for bad_input in bad_inputs:
        try:
            validate_users(bad_input)
        except ValueError:
            pass
        else:
            raise AssertionError(f"expected ValueError for {bad_input}")
    print("All checks passed")

    # --- Item 3.5 Checks: prints "All checks passed" when your code is right ---
    assert greet("ana") == "Hello, ANA"
    assert greet("ghost") == "Unknown user"

    assert check("login", 250) == "PASS"
    assert check("checkout", 900) == "FAIL (limit 800 ms)"
    assert check("search", 100) == "no SLA for search"
    assert check("checkin", 100) == "no SLA for checkin"
    print("All checks passed")


if __name__ == "__main__":
    main()
