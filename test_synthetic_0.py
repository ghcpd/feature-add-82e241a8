"""
Synthetic tests to verify that all publicly accessible names in the httpx
namespace are properly declared in httpx.__all__.
"""

import httpx


def test_all_exports_are_declared():
    """
    Every non-private name that appears in the httpx namespace must be listed
    in httpx.__all__. A mismatch means a submodule exported something that was
    not registered at the package level, breaking the public API contract.
    """
    included_private_members = {"__description__", "__title__", "__version__"}
    actual_public_names = sorted(
        (
            name
            for name in vars(httpx)
            if not name.startswith("_") or name in included_private_members
        ),
        key=str.casefold,
    )
    assert httpx.__all__ == actual_public_names


def test_all_entries_exist_in_namespace():
    """
    Every name in httpx.__all__ must actually be importable from the package.
    """
    for name in httpx.__all__:
        assert hasattr(httpx, name), f"{name!r} is in __all__ but not in the namespace"


def test_no_unexpected_public_names():
    """
    Detect if any new public symbols leaked into the httpx namespace without
    being added to __all__.
    """
    included_private_members = {"__description__", "__title__", "__version__"}
    namespace_names = {
        name
        for name in vars(httpx)
        if not name.startswith("_") or name in included_private_members
    }
    declared_names = set(httpx.__all__)

    leaked = namespace_names - declared_names
    assert not leaked, (
        f"The following names are accessible via `httpx.<name>` but are not "
        f"declared in httpx.__all__: {sorted(leaked)}"
    )
