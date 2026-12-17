from main import ENTRY

EXPECTED = "'Always be honest,' so at my wedding I rated my mother-in-law's cake 6/10 into the microphone — she scores my marriage every Christmas."


def test_entry_exact() -> None:
    assert ENTRY == EXPECTED


def test_entry_length_and_one_line() -> None:
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY
    assert "\r" not in ENTRY
    assert ENTRY.strip() == ENTRY


if __name__ == "__main__":
    test_entry_exact()
    test_entry_length_and_one_line()
    print(f"OK: {len(ENTRY)} characters, one line")
