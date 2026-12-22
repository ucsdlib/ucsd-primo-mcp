import pytest

from library_mcp.safety import build_primo_query, clean_query, tidy


def test_clean_query_removes_commas_and_semicolons():
    assert clean_query("water, rights; colorado") == "water rights colorado"


def test_clean_query_limits_length():
    assert len(clean_query("a" * 500)) == 200


def test_tidy_shortens_long_text():
    assert len(tidy("x" * 1000)) == 300


def test_tidy_keeps_none():
    assert tidy(None) is None


def test_plain_words_get_default_field_and_lose_separators():
    assert build_primo_query("water, rights; colorado") == "any,contains,water rights colorado"


@pytest.mark.parametrize(
    "q",
    [
        "title,contains,pop music,AND;sub,contains,korean",
        "isbn,contains,9780135188743",
        "holding_call_number,begins_with,PT1021",
        'any,contains,("social media" OR "social networking") AND adolescen*',
    ],
)
def test_valid_field_queries_pass_through(q):
    assert build_primo_query(q) == q


@pytest.mark.parametrize(
    "q",
    [
        "password,contains,x",  # unknown field
        "title,contains,x;DROP",  # bad tail
        "title,contains,a,b",  # comma inside value
        ",AND;".join(["title,contains,x"] * 5),  # 5 clauses, one over the limit
    ],
)
def test_invalid_field_queries_fall_back_to_keywords(q):
    out = build_primo_query(q)
    assert out.startswith("any,contains,")
    assert "," not in out[len("any,contains,") :]
    assert ";" not in out


def test_build_primo_query_limits_length():
    assert len(build_primo_query("a" * 500)) <= len("any,contains,") + 200
