from research_agent.models import EvidenceChunk
from research_agent.research.confidence import EvidenceConfidenceScorer
from research_agent.research.search_strategy import classify_query_strategy, enrich_search_request, routed_query


def test_strategy_classification_and_routing():
    request = enrich_search_request("LangGraph API documentation and architecture")
    assert classify_query_strategy(request.query) == "technical"
    assert request.strategy == "technical"
    assert "documentation" in routed_query(request)


def test_confidence_heuristic_scores_supported_claim():
    chunks = [
        EvidenceChunk(
            id="c1",
            source_id="s1",
            url="https://example.com",
            title="Example",
            text="The agent records provenance for each query, search result, fetched source, evidence chunk, and citation.",
            chunk_index=0,
        )
    ]
    report = EvidenceConfidenceScorer().score(
        query="test",
        draft="The agent records provenance for each query, search result, fetched source, evidence chunk, and citation.",
        chunks=chunks,
        sources=[],
    )
    assert report.claims
    assert report.heatmap["unsupported"] < len(report.claims)
