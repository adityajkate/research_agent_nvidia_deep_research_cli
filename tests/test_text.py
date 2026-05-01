from research_agent.utils.text import load_json_object, stable_hash


def test_load_json_object_from_fence():
    assert load_json_object('```json\n{"a": 1}\n```') == {"a": 1}


def test_stable_hash_length():
    assert len(stable_hash("abc", 8)) == 8
    assert stable_hash("abc", 8) == stable_hash("abc", 8)
