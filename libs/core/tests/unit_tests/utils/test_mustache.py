from collections import ChainMap, UserDict
from types import MappingProxyType

from langchain_core.utils.mustache import render


def test_mustache_render_supports_all_mapping_types() -> None:
    """Verify mustache render handles ChainMap, UserDict, MappingProxyType, and dict."""
    template = "Hello {{name}}, welcome to {{place}}!"

    # Standard dict
    assert (
        render(template, {"name": "Alice", "place": "Wonderland"})
        == "Hello Alice, welcome to Wonderland!"
    )

    # ChainMap
    chain_map = ChainMap({"name": "Bob"}, {"place": "Builderland"})
    assert render(template, chain_map) == "Hello Bob, welcome to Builderland!"

    # UserDict
    user_dict = UserDict({"name": "Charlie", "place": "Chocolate Factory"})
    assert (
        render(template, user_dict) == "Hello Charlie, welcome to Chocolate Factory!"
    )

    # MappingProxyType
    mapping_proxy = MappingProxyType({"name": "Dave", "place": "Space"})
    assert render(template, mapping_proxy) == "Hello Dave, welcome to Space!"
