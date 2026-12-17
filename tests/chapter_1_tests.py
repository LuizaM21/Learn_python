from urllib.parse import parse_qs
import pytest
from effective_python.chapter_1 import *


"""item 2.1-----PEP 8 function style-------------"""
@pytest.mark.parametrize(
    "latencies, expected_result",
    [
    ([100, 200], 150),
    ([150, 200, 175], 175),
    ([120], 120),
    ([], None)
    ],
    ids=str
)
def test_avg_latency(latencies, expected_result):
    assert avg_latency(list(latencies)) == expected_result


"""item 2.2-----Class Name in PEP 8 way-------------"""
@pytest.mark.parametrize(("requested", "expected"),
                         [
                             pytest.param(50, 50, id="below cap is kept"),
                             pytest.param(MAX_USERS, MAX_USERS, id="exactly at cap is kept"),
                             pytest.param(MAX_USERS + 1, MAX_USERS, id="one above cap is capped"),
                             pytest.param(800, MAX_USERS, id="far above cap is capped"),
                          ],
                        )
def test_load_profile_class(requested, expected):
    profile = LoadProfile(users=requested, ramp=10)
    assert profile.users == expected


"""item 2.4-------Parentheses instead of backslashes-------------"""
@pytest.mark.parametrize(
    ("dns", "connect", "tls", "server", "transfer", "expected"),
    [
        (1, 2, 3, 4, 5, 15),
        (2, 3, 4, 5, 6, 20)
    ],
    ids=str
)
def test_total_latency(dns, connect, tls, server, transfer, expected):
    assert total_latency(dns, connect, tls, server, transfer) == expected


"""item 3.1-------Remove the global counter-------------"""
@pytest.mark.parametrize(
    "status_input, expected_result",
[
    ([200, 500, 503, 404], 2),
    ([], 0),
    ([200, 201], 0)
    ],
    ids=str
)
def test_count_server_errors(status_input, expected_result):
    assert count_server_errors(status_input) == expected_result


"""item 3.2-------Every path assigns or raises-------------"""
@pytest.mark.parametrize(
    "env_url, expected_url",
    [
        ("prod", PROD_URL),
        ("staging", STAGING_URL),
    ],
    ids=str
)
def test_pick_url(env_url, expected_url):
    assert pick_url(env_url) == expected_url

def test_pick_url_error():
    with pytest.raises(ValueError, match="unknown environment 'dev'; expected 'prod' or 'staging'"):
        pick_url("dev")


"""item 3.3-------Guard the division-------------"""
@pytest.mark.parametrize(
    "errors, total, expected_result",
    [
        (5, 100, 0.05),
        (0, 0 , 0.0),
        (3, 0, 0.0)
    ],
ids=str)
def test_error_rate(errors, total, expected_result):
    assert error_rate(errors, total) == expected_result


"""item 3.4-------raise, not assert-------------"""
@pytest.mark.parametrize(
    "bad_input",
    [
        -5, 2.5, True, "50", None, float("nan")
     ],
    ids=str)
def test_validate_user_bad_inputs(bad_input):
    with pytest.raises(ValueError, match="int, got"):
        validate_users(bad_input)



"""item 3.5-------Handle a value that may be None-------------"""
@pytest.mark.parametrize(
"name, expected_output",
    [
        ("ana", "Hello, ANA"),
        ("john", "Unknown user")
     ],
ids=str
)
def test_greet_output(name, expected_output):
    assert greet(name) == expected_output

@pytest.mark.parametrize(
"endpoint, p95, expected_output",
    [
        ("login", 250, "PASS"),
        ("checkout", 900, "FAIL (limit 800 ms)"),
        ("search", 100, "no SLA for search"),
        ("checkin", 100, "no SLA for checkin")
     ],
ids=str
)
def test_check_output_message(endpoint, p95, expected_output):
    assert check(endpoint, p95) == expected_output

"""Item 4.1-------Helper functions over complex expressions-------"""
@pytest.mark.parametrize("key, default, expected_result",
                         [
                             ("users",0, 50),
                             ("ramp", 0,0),
                             ("duration", 0, 0),
                             ("duration", 60, 60),
                             ("ramp", 30, 30)],
                         ids=str)
def test_get_first_int(key, default, expected_result):
    # {'users': ['50'], 'ramp': [''], 'hold': ['300']}
    params = parse_qs("users=50&ramp=&hold=300",
                      keep_blank_values=True)
    assert get_first_int(params, key, default) == expected_result

@pytest.mark.parametrize("config, expected_result",
                         [
                            pytest.param({"retries": 0},0, id="retrieves the existent value of 0"),
                            pytest.param({"retries": 5}, 5, id="returns the existent value of 5"),
                            pytest.param({}, 3,id="returns the default value for an empty dict"),
                            pytest.param({"users": 50}, 3, id="returns the default value for a key that does not match")
                        ],
                    )
def test_get_retries(config, expected_result):
    assert get_retries(config) == expected_result

@pytest.mark.parametrize("latencies, sla_ms, err_rate, expected_result",
                         [([100] * 100, 200, 0.0, False),
                          ([100] * 90 + [900] * 10, 200, 0.0, True),
                          ([100] * 90 + [900] * 10, 200, 0.5, False)])
def test_is_regression_fast_response(latencies, sla_ms, err_rate, expected_result):
    assert is_regression(latencies, sla_ms, err_rate) == expected_result

@pytest.mark.parametrize("env, key, default, expected_result",
                         [
                             pytest.param({"USERS": "50"}, "USERS", 10, 50, id="value is parsed"),
                             pytest.param({"RAMP": ""}, "RAMP", 30, 30, id="blank uses default"),
                             pytest.param({}, "MISSING", 7, 7, id="missing uses default"),
                             pytest.param({"X": " 42 "}, "X", 9, 42, id="surrounding spaces ignored"),
                             pytest.param({"X": "0"}, "X", 9, 0, id="zero string is a real value"),
                             pytest.param({"X": " 0 "}, "X", 9, 0, id="zero with spaces is a real value"),
                         ],
                        )
def test_env_int(env, key, default, expected_result):
    assert env_int(env,key, default) == expected_result

@pytest.mark.parametrize("bad", ["abc", "4.5"])
def test_env_int_invalid_value_raises(bad):
    with pytest.raises(ValueError):
        env_int({"X": bad}, "X", 5)

@pytest.mark.parametrize("results_list, expected_result",
                         [
                             pytest.param(
                                 [("login", 120), ("checkout", 410)],
                                 ['#1: login = 120 ms', '#2: checkout = 410 ms'],
                                          id="values are formated correctly"),
                             pytest.param([],
                                          [],
                                          id="an empty list is returned for empty results"),
                             pytest.param([("checkin", 0)],
                                          ['#1: checkin = 0 ms'],
                                          id="a value of 0 does not impact the formating"),
                             pytest.param([("", 0)],
                                          ['#1:  = 0 ms'],
                                          id="an empty str does not impact the formating"),
                             pytest.param([("x", 2.5)],
                                          ['#1: x = 2.5 ms'],
                                          id="a float value is formated correctly"),
                            ],
                        )
def test_format_ranking_output(results_list, expected_result):
    assert format_ranking(results_list) == expected_result

@pytest.mark.parametrize("unsorted_input, expected_result",
                         [
                             pytest.param([900, 120, 410, 135],
                                          [120, 135, 410, 900],
                                          id="the return list is in ascending order"
                                          ),
                             pytest.param([1], [1],
                                          id="sort a single item"
                                          ),
                             pytest.param([],[],
                                          id="sort an empty list"
                                          ),
                             pytest.param([3, 3, 1], [1, 3, 3],
                                          id="sort with duplicate values"
                                          ),
                             pytest.param([3, 2, 1],
                                          [1, 2, 3],
                                          id="reverse sorted"),     # the most swaps
                             pytest.param([0, -5, 2, -1],
                                          [-5, -1, 0, 2],
                                          id="negatives"),
                             pytest.param(
                                 [1, 2, 3],
                                 [1, 2, 3],
                                 id="already sorted"),
                            ]
                         )
def test_bubble_sort(unsorted_input, expected_result):
    assert bubble_sort(unsorted_input) == expected_result


@pytest.mark.parametrize("endpoint_input, expected_result",
                         [
                             pytest.param("localhost:8080",
                                          ("localhost", 8080),
                                          id="explicit port"
                                          ),
                             pytest.param("db.internal",
                                          ("db.internal", 80),
                                          id="default port"
                                          ),
                             pytest.param("api.example.com:443",
                                          ("api.example.com", 443),
                                          id="api.example.com:443"
                                          ),
                             pytest.param("user:pass:8080",
                                          ("user:pass", 8080),
                                          id="user:pass:8080"),
                             pytest.param(":9000",
                                          ("", 9000),
                                          id="port without endpoint"),
                            ]
                         )
def test_parse_endpoint(endpoint_input, expected_result):
    assert parse_endpoint(endpoint_input) == expected_result

def test_parse_endpoint_invalid_port_raises():
    with pytest.raises(ValueError):
        parse_endpoint("host:abc")

def test_slow_endpoint():
    lat = {"login": 120, "search": 450, "checkout": 900}
    assert slow_endpoints(lat, 400) == ['checkout', 'search']

def test_slow_endpoint_returns_empty_list():
    lat = {"login": 120, "search": 450, "checkout": 900}
    assert slow_endpoints(lat, 1000) == []
