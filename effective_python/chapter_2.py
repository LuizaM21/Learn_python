"""Item 10.1-----Know the differences between bytes and str----"""


def to_str(value: str | bytes) -> str:
    if isinstance(value, bytes):
        return value.decode("utf-8")
    if isinstance(value, int | float):
        raise TypeError("Invalid type of input! Expected str or bytes but got int")
    return value

def to_bytes(value: bytes| str) -> bytes:
    if isinstance(value, str):
        return value.encode("utf-8")
    return value


"""Item 10.2---differences between bytes and str-Payload size in bytes---"""


def utf8_size(text):
    return len(text.encode("utf-8"))


"""Item 10.3-------------Write and read binary data-----------------------"""


def roundtrip(path, data):
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        return f.read()

"""Item 10.4------Read a text file with an explicit encoding-------"""

def read_lines(path):
    with open(path, encoding="utf-8") as f:
        return f.read().splitlines()

"""Item 10.5-------The silent bytes == str bug----------"""
def is_ok(raw_status):
    return to_str(raw_status).strip() == "OK"



def main():
    assert is_ok(b"OK") is True
    assert is_ok(b"OK\r\n") is True
    assert is_ok(b"KO") is False
    assert is_ok("KO") is False

if __name__ == "__main__":
    main()
