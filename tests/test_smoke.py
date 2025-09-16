def test_imports():
    import extractor
    from extractor.config.container import build_service
    from extractor.llm.prompts import build_structuring_prompt
    assert hasattr(extractor, "__version__")
