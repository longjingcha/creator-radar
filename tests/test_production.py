import asyncio
import json
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock

import pytest

from scripts import production
from src.models import AIConfig, Config, SourcesConfig, WeChatConfig
from src.services.publisher import DeliveryCount, PublishedDigest


@pytest.fixture
def state(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    session = {
        "bot_token": "private-test-token", "user_id": "test-user",
        "context_token": "initial-context", "context_sends": 2,
        "context_updated_at": "2026-12-28T02:00:00+00:00",
    }
    monkeypatch.setenv("WECHAT_SESSION_JSON", json.dumps(session))
    return session


def test_state_roundtrip_preserves_reply_budget_and_history(state):
    production.restore_state()
    session = {**state, "context_sends": 6}
    Path("data/wechat_session.json").write_text(json.dumps(session), encoding="utf-8")
    Path("data/seen.json").write_text('{"items": ["test-id"]}', encoding="utf-8")
    production.save_state()
    encrypted = production.STATE_FILE.read_bytes()
    assert b"private-test-token" not in encrypted
    assert b"initial-context" not in encrypted
    # Simulate another runner, including a stale starting session from Secrets.
    Path("data/wechat_session.json").write_text(json.dumps(state), encoding="utf-8")
    Path("data/seen.json").write_text('{}', encoding="utf-8")
    production.restore_state()
    assert json.loads(Path("data/wechat_session.json").read_text())["context_sends"] == 6
    assert json.loads(Path("data/seen.json").read_text()) == {"items": ["test-id"]}


def test_newer_secret_context_replaces_cached_context(state, monkeypatch):
    production.restore_state()
    production.save_state()
    newer = {**state, "context_token": "new-context", "context_sends": 0,
             "context_updated_at": "2026-12-29T02:00:00+00:00"}
    monkeypatch.setenv("WECHAT_SESSION_JSON", json.dumps(newer))
    production.restore_state()
    assert json.loads(Path("data/wechat_session.json").read_text()) == newer


def test_new_qr_login_discards_unreadable_old_cache(state, monkeypatch):
    production.restore_state()
    production.save_state()
    replacement = {**state, "bot_token": "replacement-test-token"}
    monkeypatch.setenv("WECHAT_SESSION_JSON", json.dumps(replacement))
    production.restore_state()
    assert json.loads(Path("data/wechat_session.json").read_text()) == replacement


def test_state_cannot_restore_arbitrary_paths(state):
    production.STATE_FILE.parent.mkdir()
    payload = production.state_cipher(state).encrypt(b'{"../unexpected.json": {}}')
    production.STATE_FILE.write_bytes(payload)
    with pytest.raises(ValueError, match="Unexpected files"):
        production.restore_state()
    assert not Path("unexpected.json").exists()


@pytest.mark.parametrize("value", ["", "not-json", "[]", '{"bot_token":true}'])
def test_invalid_secret_is_rejected_without_echoing_it(state, monkeypatch, value):
    monkeypatch.setenv("WECHAT_SESSION_JSON", value)
    with pytest.raises(ValueError, match="complete logged-in session"):
        production.restore_state()


@pytest.mark.parametrize("delivery, expected_success", [
    (DeliveryCount(1, 1), True), (DeliveryCount(0, 1), False),
    (DeliveryCount(0, 0), False), (None, False),
])
def test_production_requires_confirmed_wechat_delivery(state, monkeypatch, delivery, expected_success):
    Path("data").mkdir()
    config = Config(
        ai=AIConfig(provider="openai", model="test", api_key_env="TEST_PRODUCTION_KEY", languages=["zh"]),
        sources=SourcesConfig(), wechat=WeChatConfig(enabled=True, languages=["zh"]),
    )
    Path("data/config.github.json").write_text(config.model_dump_json(), encoding="utf-8")
    monkeypatch.setenv("TEST_PRODUCTION_KEY", "test-key")
    digest = PublishedDigest("zh", pages_saved=True, deliveries={"WeChat": delivery} if delivery else {})
    runner = SimpleNamespace(run=AsyncMock(return_value=[digest]))
    monkeypatch.setattr(production, "HorizonOrchestrator", Mock(return_value=runner))
    instant = datetime(2026, 12, 28, 22, tzinfo=timezone.utc)
    monkeypatch.setattr(production, "datetime", SimpleNamespace(now=lambda tz: instant.astimezone(tz)))
    if expected_success:
        asyncio.run(production.run_digest())
    else:
        with pytest.raises(RuntimeError, match="not delivered completely"):
            asyncio.run(production.run_digest())
    runner.run.assert_awaited_once_with(force_hours=24, date="2026-12-29")
    receipt = json.loads(Path("data/production-result.json").read_text())
    assert receipt["wechat_delivered"] is expected_success
    assert receipt["date"] == "2026-12-29"
