from sdc.rag.retriever import KeywordRetriever


def test_retrieves_ssi_sop_with_citation():
    hits = KeywordRetriever().retrieve("SSI custodian account mismatch")
    assert hits
    assert hits[0].document == "SOP-01-ssi-mismatch"
    assert hits[0].section


def test_no_hits_for_unrelated_query():
    assert KeywordRetriever().retrieve("zzzz qqqq") == []
