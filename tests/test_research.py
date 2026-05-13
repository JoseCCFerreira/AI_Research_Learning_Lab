from src.research_platform import connect_sqlite, ingest_text, search, generate_flashcards, build_duckdb, q
from src.ai_local import ask_local_ai

def test_ingest_search_flashcards_duckdb():
    con=connect_sqlite(); doc=ingest_text(con,'Test Doc','Local retrieval augmented learning improves study workflows.','test'); assert doc
    assert len(search('retrieval learning'))>0
    assert len(generate_flashcards(con))>0
    assert build_duckdb(); assert len(q('select * from mart_document_coverage'))>0

def test_ai_fallback():
    assert ask_local_ai('resumo')['text']
