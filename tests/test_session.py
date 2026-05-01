from research_agent.research.session import SessionStore


def test_session_create_roundtrip(tmp_path):
    store = SessionStore(tmp_path)
    manifest = store.create("test query", depth="quick", config_snapshot={"x": 1})
    loaded = store.load_manifest(manifest.run_id)
    assert loaded.query == "test query"
    assert loaded.config == {"x": 1}
