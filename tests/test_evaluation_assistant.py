import json
import runpy
from pathlib import Path

from mesures import evaluer_assistant


def test_evaluation_reelle(capsys):
    evaluer_assistant.main()

    sortie = capsys.readouterr().out
    assert "hit@1 = 87%" in sortie
    assert "hit@3 = 100%" in sortie
    assert "(15 cas)" in sortie


def test_evaluation_question_inconnue(tmp_path, monkeypatch, capsys):
    faq = tmp_path / "faq"
    faq.mkdir()
    (faq / "test.md").write_text(
        "# FAQ\\n\\n## Livraison\\nLe colis arrive demain.\\n",
        encoding="utf-8",
    )

    cas = [
        {
            "question": "Astronomie Jupiter",
            "source": "test.md",
        }
    ]
    (tmp_path / "eval_assistant.json").write_text(json.dumps(cas), encoding="utf-8")

    monkeypatch.setattr(evaluer_assistant, "DONNEES", tmp_path)
    evaluer_assistant.main()

    sortie = capsys.readouterr().out
    assert "aucun passage" in sortie
    assert "hit@1 = 0%" in sortie
    assert "hit@3 = 0%" in sortie


def test_execution_module(capsys):
    runpy.run_path(
        str(Path("mesures/evaluer_assistant.py")),
        run_name="__main__",
    )
    assert "hit@3 = 100%" in capsys.readouterr().out
