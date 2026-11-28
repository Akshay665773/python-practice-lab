from file_organizer.rules import destination_for

MAP = {"pdf": "documents", "csv": "data"}


def test_known_extension():
    assert destination_for("report.pdf", MAP) == "documents"


def test_extension_is_case_insensitive():
    assert destination_for("SALES.CSV", MAP) == "data"


def test_unknown_goes_to_default():
    assert destination_for("mystery.xyz", MAP) == "other"
    assert destination_for("noextension", MAP, default="misc") == "misc"


# TODO: mover tests using tmp_path (collision, dry-run moves nothing, idempotent second run)
