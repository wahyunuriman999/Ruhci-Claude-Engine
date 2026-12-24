from ruhci.engine.core import RuhciEngine


def test_relative_checkout_under_venv_named_parent(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    repo = tmp_path / "venv-tools" / "project"
    repo.mkdir(parents=True)
    (repo / "billing.py").write_text("def billing(): return 42\n", encoding="utf8")
    (repo / ".venv").mkdir()
    (repo / ".venv" / "billing_copy.py").write_text("def billing(): pass\n")
    engine = RuhciEngine("venv-tools/project")
    results = engine.compile_context("billing")
    assert [row["filepath"] for row in results] == [(repo / "billing.py").as_posix()]
