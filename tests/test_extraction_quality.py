from aetheris.api import summarize

def test_repeated_lines_are_deduplicated():
    title = "A source title with adequate length"
    fact = "A fact from the original source document"
    heading, facts = summarize("\n".join([title, fact, fact, title]))
    assert heading == title
    assert facts == [fact]
