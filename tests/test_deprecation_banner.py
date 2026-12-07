import json
import re
from pathlib import Path

import claude_unlimited.cli as cli
import claude_unlimited.daemon_installer as daemon_installer

ROOT = Path(__file__).resolve().parents[1]
STATIC = ROOT / "claude_unlimited" / "static"
LOCALES = ROOT / "claude_unlimited" / "locales"
PROJECT_URL = "https://github.com/Mabuti/tokenwell"
MIGRATION_URL = "https://github.com/Mabuti/tokenwell/blob/main/docs/migrating-from-claude-unlimited.md"
CLI_NOTICE = (
    "Claude Unlimited is deprecated and no longer maintained; it continues as Tokenwell: "
    "https://github.com/Mabuti/tokenwell"
)


def test_banner_is_in_shell_with_required_links_and_targets():
    page = (STATIC / "index.html").read_text(encoding="utf-8")
    shell_start = page.index('<div class="main-inner">')
    view_start = page.index('data-view-panel="overview"', shell_start)
    banner_start = page.index('id="deprecationBanner"')
    banner_end = page.index(f'href="{MIGRATION_URL}"', banner_start)
    banner_end = page.index('</div>', banner_end) + len('</div>')
    banner = page[banner_start:banner_end]
    assert shell_start < banner_start < view_start
    assert 'role="region"' in page[banner_start:banner_end]
    assert f'href="{PROJECT_URL}" target="_blank" rel="noopener noreferrer"' in banner
    assert f'href="{MIGRATION_URL}" target="_blank" rel="noopener noreferrer"' in banner


def test_english_strings_match_required_copy_and_html_fallback():
    en = json.loads((LOCALES / "en.json").read_text(encoding="utf-8"))
    assert en["deprecation.message"] == "Claude Unlimited is no longer supported or maintained. It continues as Tokenwell."
    assert en["deprecation.migrate"] == "Migrate to Tokenwell"
    page = (STATIC / "index.html").read_text(encoding="utf-8")
    assert f'data-i18n="deprecation.message">{en["deprecation.message"]}</a>' in page
    assert f'data-i18n="deprecation.migrate">{en["deprecation.migrate"]}</a>' in page


def test_all_locales_include_deprecation_keys():
    required = {"deprecation.message", "deprecation.migrate", "deprecation.region_label"}
    for locale in ("en", "de", "es", "ro"):
        strings = json.loads((LOCALES / f"{locale}.json").read_text(encoding="utf-8"))
        assert required <= strings.keys(), locale


def test_app_does_not_persist_banner_dismissal():
    app = (STATIC / "app.js").read_text(encoding="utf-8")
    assert not re.search(r"localStorage\s*\.\s*setItem\s*\([^)]*(?:deprecation|banner)", app, re.I)


def test_status_notice_uses_stderr_without_changing_stdout(monkeypatch, capsys):
    monkeypatch.setattr(daemon_installer, "status", lambda: {"installed": False, "running": False, "pid": None})
    assert cli.status() == 0
    captured = capsys.readouterr()
    assert captured.err.splitlines().count(CLI_NOTICE) == 1
    assert captured.out.startswith(f"Claude Unlimited {cli.__version__}\n")
    assert captured.out.endswith(
        "Not installed as a background service. Run `claude-unlimited install` to have it start automatically on login, "
        "or `claude-unlimited start` to run it in the foreground of this terminal for now.\n"
    )


def test_doctor_notice_uses_stderr_without_changing_stdout(monkeypatch, capsys, tmp_path):
    monkeypatch.setattr(cli.updater, "ensure_cli_aliases", lambda *a, **kw: None)
    monkeypatch.setattr(daemon_installer, "status", lambda: {"installed": False, "running": False, "pid": None})
    monkeypatch.setattr(cli.hud_installer, "is_supported", lambda: False)
    monkeypatch.setattr("claude_unlimited.config.APP_DIR", tmp_path)
    monkeypatch.setattr("claude_unlimited.config.CONFIG_FILE", tmp_path / "config.json")
    assert cli.doctor() == 0
    captured = capsys.readouterr()
    assert captured.err.splitlines().count(CLI_NOTICE) == 1
    assert "Claude Unlimited is deprecated" not in captured.out
    assert "Result: READY\n" in captured.out


def test_banner_prints_deprecation_notice_to_stderr(capsys):
    cli._banner()
    captured = capsys.readouterr()
    assert captured.out == f"Claude Unlimited {cli.__version__}\n{'=' * (18 + len(cli.__version__))}\n"
    assert captured.err == CLI_NOTICE + "\n"
