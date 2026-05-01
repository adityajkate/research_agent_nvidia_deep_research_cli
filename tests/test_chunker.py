from research_agent.research.chunker import TextChunker


def test_chunker_respects_character_budget_and_overlap():
    text = "alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu nu xi omicron"
    chunks = TextChunker(chunk_size=32, chunk_overlap=6).chunk(text)
    assert len(chunks) > 1
    assert all(len(chunk) <= 32 for chunk in chunks)
    assert chunks[0] != chunks[1]
