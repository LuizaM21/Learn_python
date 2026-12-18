from importlib.resources import path
import pytest
from effective_python.chapter_2 import to_str, to_bytes, utf8_size, roundtrip, read_lines, is_ok

@pytest.mark.parametrize(
    "input_value, expected_result",
    [
    pytest.param(b"caf\xc3\xa9", "café", id="convert from bytes to str"),
    pytest.param("café", "café", id="string input remains the same"),
    ]
)
def test_to_str(input_value, expected_result):
    assert to_str(input_value) == expected_result

def test_to_str_invalid_utf8_raises():
    with pytest.raises(UnicodeDecodeError):
        to_str(b"\xff")

def test_to_str_int_input_raises():
    with pytest.raises(TypeError, match="Invalid type of input! Expected str or bytes but got int"):
        to_str(42)  # ty: ignore[invalid-argument-type]

def test_round_trip():
    assert to_str(to_bytes("café")) == "café"

@pytest.mark.parametrize(
    "input_value, expected_result",
    [
    pytest.param("café",b"caf\xc3\xa9", id="convert from str to bytes"),
    pytest.param(b"raw", b"raw", id="bytes input remains the same"),
    ]
)
def test_to_bytes(input_value, expected_result):
    assert to_bytes(input_value) == expected_result

@pytest.mark.parametrize(
    "input_value, expected_value",[
        pytest.param("abc", 3,id="input abc returns 3"),
        pytest.param("é",2, id="input é returns 2"),
        pytest.param("ẞ",3, id="input ẞ returns 3"),
        pytest.param("寿司", 6,id="input 寿司 returns 6"),
        pytest.param('😀',4, id="input 😀 returns 4"),
        pytest.param("", 0,id="empty str returns 0")
    ],
)
def test_ut8_bytes_size(input_value, expected_value):
    assert utf8_size(input_value) == expected_value


def test_roundtrip(tmp_path):
    path = tmp_path /"data.bin"
    assert roundtrip(path, b"\xf1\xf2\xf3") == b"\xf1\xf2\xf3"



@pytest.mark.parametrize(
    "data",
    [
        pytest.param(b"\xf1\xf2\xf3", id="non-utf8 bytes"),
        pytest.param(b"", id="empty"),
        pytest.param(bytes(range(256)), id="every byte value"),
        pytest.param(b"line1\r\nline2\n", id="line endings kept as-is"),
    ],
)
def test_roundtrip_returns_same_bytes(tmp_path, data):
    path = tmp_path / "data.bin"
    assert roundtrip(path, data) == data

def test_roundtrip_overwrites_existing_file(tmp_path):
    path = tmp_path / "data.bin"
    path.write_bytes(b"old content that is longer")

    assert roundtrip(path, b"new") == b"new"

def test_read_lines_returns_text_utf_8(tmp_path):
    path = tmp_path / "name.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write("café\n寿司\n")
    assert read_lines(path) == ["café", "寿司"]

@pytest.mark.parametrize(
    ("raw_input", "expected"),
    [
        pytest.param(b"OK", True, id="bytes OK is True"),
        pytest.param(b"OK\r\n", True, id="bytes OK with newline is True"),
        pytest.param(b"KO", False, id="bytes with another status is False"),
        pytest.param("OK", True, id="str OK is accepted"),
        pytest.param(" OK  ", True, id="str OK with white space is accepted"),
        pytest.param("KO", False, id="str with another status is False"),
    ],
)
def test_is_ok(raw_input, expected):
    assert is_ok(raw_input) == expected

def test_is_ok_invalid_utf8_raises():
    with pytest.raises(UnicodeDecodeError):
        is_ok(b"\xffOK")
