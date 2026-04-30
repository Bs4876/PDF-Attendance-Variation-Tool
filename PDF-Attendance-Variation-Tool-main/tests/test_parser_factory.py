from app.parser_factory import get_tools_for_type


def test_get_tools_a():
    p, g, r = get_tools_for_type("TYPE_A")
    assert p is not None and g is not None and r is not None


def test_get_tools_b():
    p, g, r = get_tools_for_type("TYPE_B")
    assert p is not None and g is not None and r is not None
