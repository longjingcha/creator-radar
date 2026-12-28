"""Actions runner: preserve encrypted state and require confirmed WeChat delivery."""

import argparse
import asyncio
import base64
import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from src.common.files import atomic_write_text
from src.orchestrator import HorizonOrchestrator
from src.services.wechat import WeChatSession
from src.storage.manager import StorageManager


STATE_FILE = Path(".horizon-state/production.enc")
STATE_NAMES = ("wechat_session.json", "seen.json", "bilibili_snapshots.json")
BEIJING = timezone(timedelta(hours=8))


def seed_session() -> dict:
    try:
        data = json.loads(os.environ.get("WECHAT_SESSION_JSON", ""))
        if not isinstance(data, dict):
            raise ValueError
        if not all(isinstance(data.get(k), str) and data[k] for k in ("bot_token", "user_id", "context_token")):
            raise ValueError
        session = WeChatSession(**{k: v for k, v in data.items() if k in WeChatSession.__dataclass_fields__})
        if not session.ready:
            raise ValueError
    except (ValueError, TypeError):
        raise ValueError("WECHAT_SESSION_JSON must contain a complete logged-in session") from None
    return data


def state_cipher(seed: dict) -> Fernet:
    # Domain-separated key from the existing high-entropy bot credential.
    key = HKDF(
        algorithm=hashes.SHA256(), length=32, salt=None,
        info=b"horizon-actions-state-v1",
    ).derive(seed["bot_token"].encode("utf-8"))
    return Fernet(base64.urlsafe_b64encode(key))


def context_time(session: dict) -> datetime:
    try:
        value = datetime.fromisoformat(session.get("context_updated_at") or session.get("logged_in_at") or "")
        return value.replace(tzinfo=timezone.utc) if value.tzinfo is None else value
    except (ValueError, TypeError):
        return datetime.min.replace(tzinfo=timezone.utc)


def restore_state() -> None:
    seed = seed_session()
    Path("data").mkdir(parents=True, exist_ok=True)
    files = {}
    if STATE_FILE.exists():
        try:
            files = json.loads(state_cipher(seed).decrypt(STATE_FILE.read_bytes()))
        except InvalidToken:
            print("Cached state does not match this login; starting from the supplied session.")
        if not isinstance(files, dict) or set(files) - set(STATE_NAMES):
            raise ValueError("Unexpected files in encrypted production state")
    cached = files.get("wechat_session.json", {})
    if not isinstance(cached, dict):
        raise ValueError("Invalid cached WeChat session")
    if (cached.get("user_id") != seed["user_id"]
            or context_time(seed) > context_time(cached)):
        files["wechat_session.json"] = seed
    elif not cached:
        files["wechat_session.json"] = seed
    for name in STATE_NAMES:
        if name in files:
            atomic_write_text(Path("data") / name, json.dumps(files[name], ensure_ascii=False) + "\n")
    print("Production session and available history restored.")


def save_state() -> None:
    seed = seed_session()
    files = {
        name: json.loads((Path("data") / name).read_text(encoding="utf-8"))
        for name in STATE_NAMES if (Path("data") / name).exists()
    }
    if not files.get("wechat_session.json"):
        raise ValueError("Cannot save state without a WeChat session")
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    payload = state_cipher(seed).encrypt(json.dumps(files, ensure_ascii=False).encode("utf-8"))
    atomic_write_text(STATE_FILE, payload.decode("ascii"))
    print("Encrypted production state saved.")


async def run_digest() -> None:
    storage = StorageManager(config_path="data/config.github.json")
    config = storage.load_config()
    if not config.wechat or not config.wechat.enabled or "zh" not in config.ai.languages:
        raise ValueError("Production requires the Chinese digest and WeChat delivery")
    if config.wechat.languages is not None and "zh" not in config.wechat.languages:
        raise ValueError("Production WeChat language filter must include zh")
    if not os.environ.get(config.ai.api_key_env):
        raise ValueError("Production AI API key is missing")
    date = datetime.now(BEIJING).date().isoformat()
    published = await HorizonOrchestrator(config, storage).run(force_hours=24, date=date)
    deliveries = [d.deliveries.get("WeChat") for d in published if d.language == "zh"]
    delivered = bool(deliveries) and all(d and d.expected > 0 and d.sent == d.expected for d in deliveries)
    result = {"date": date, "wechat_delivered": delivered, "languages": [d.language for d in published]}
    atomic_write_text(Path("data/production-result.json"), json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    if not delivered:
        raise RuntimeError("Chinese WeChat digest was not delivered completely; inspect the run log")
    print("Production check passed: Chinese WeChat digest delivered completely.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("restore-state", "save-state", "run"))
    action = parser.parse_args().action
    if action == "restore-state":
        restore_state()
    elif action == "save-state":
        save_state()
    else:
        asyncio.run(run_digest())


if __name__ == "__main__":
    main()
