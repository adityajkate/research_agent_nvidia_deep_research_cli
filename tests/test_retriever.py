from research_agent.models import EvidenceChunk
from research_agent.research.retriever import LexicalRetriever


def test_retriever_ranks_relevant_chunk_first():
    chunks = [
        EvidenceChunk(id="1", source_id="s1", url="https://a", text="cats and dogs", chunk_index=0),
        EvidenceChunk(id="2", source_id="s2", url="https://b", text="transformers and agent frameworks", chunk_index=0),
    ]
    results = LexicalRetriever(chunks).retrieve("agent frameworks", top_k=1)
    assert results[0].id == "2"
