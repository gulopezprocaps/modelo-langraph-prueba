from __future__ import annotations


def test_service_builds():
    from extractor.config.container import build_service

    svc = build_service(use_llm=False)
    assert svc is not None

