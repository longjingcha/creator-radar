"""Read public Bilibili popular videos and retain daily engagement snapshots."""

from __future__ import annotations

import json
import logging
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import httpx

from .base import BaseScraper, FetchResult
from ..models import BilibiliConfig, ContentItem, SourceType

logger = logging.getLogger(__name__)


class BilibiliScraper(BaseScraper):
    """Collect the public popular list only; no keyword search or subtitles."""

    API = "https://api.bilibili.com/x/web-interface/popular"

    def __init__(self, config: BilibiliConfig, http_client: httpx.AsyncClient):
        super().__init__(config.model_dump(), http_client)
        self.bili_config = config

    async def fetch(self, since: datetime) -> FetchResult:
        result = FetchResult()
        if not self.bili_config.enabled:
            return result
        try:
            response = await self.client.get(
                self.API,
                params={"ps": self.bili_config.fetch_limit, "pn": 1},
                headers={
                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36",
                    "Referer": "https://www.bilibili.com/",
                },
            )
            response.raise_for_status()
            payload = response.json()
            if payload.get("code") != 0:
                raise ValueError(f"Bilibili API code {payload.get('code')}")
            videos = (payload.get("data") or {}).get("list") or []
            items = [item for video in videos if (item := self._to_item(video)) is not None]
            self._apply_snapshots(items)
            result.items.extend(items)
            result.successful += 1
        except Exception as exc:
            result.fail("popular", exc)
            logger.warning("Bilibili popular list unavailable: %s", exc)
        return result

    def _to_item(self, video: dict[str, Any]) -> ContentItem | None:
        bvid = str(video.get("bvid") or "").strip()
        title = str(video.get("title") or "").strip()
        owner = video.get("owner") or {}
        stat = video.get("stat") or {}
        if not bvid or not title:
            return None
        published = video.get("pubdate")
        if not published:
            return None
        published_at = datetime.fromtimestamp(int(published), tz=timezone.utc)
        stats = {
            "view_count": int(stat.get("view") or 0),
            "favorite_count": int(stat.get("like") or 0),
            "coin_count": int(stat.get("coin") or 0),
            "reply_count": int(stat.get("reply") or 0),
            "favorite_total": int(stat.get("favorite") or 0),
            "share_count": int(stat.get("share") or 0),
            "video_id": bvid,
            "category_name": video.get("tname") or "",
            "category": self.bili_config.category,
            "growth_status": "baseline_pending",
        }
        return ContentItem(
            id=self._generate_id("bilibili", "video", bvid),
            source_type=SourceType.BILIBILI,
            title=title,
            url=f"https://www.bilibili.com/video/{bvid}",
            content=str(video.get("desc") or "")[:4000] or None,
            author=str(owner.get("name") or "B站创作者"),
            published_at=published_at,
            profile=self.bili_config.profile,
            metadata=stats,
        )

    def _apply_snapshots(self, items: list[ContentItem]) -> None:
        path = Path(self.bili_config.snapshot_path)
        if not path.is_absolute():
            path = Path.cwd() / path
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            history = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
            if not isinstance(history, dict):
                history = {}
        except (OSError, json.JSONDecodeError):
            history = {}

        today = datetime.now(timezone.utc).date().isoformat()
        for item in items:
            bvid = item.metadata["video_id"]
            observations = history.setdefault(bvid, [])
            if observations and observations[-1].get("date") == today:
                observations[-1] = self._observation(item, today)
            else:
                observations.append(self._observation(item, today))
            observations[:] = observations[-30:]
            if len(observations) >= 2:
                previous = observations[-2]
                item.metadata["growth_status"] = "measured"
                for key in ("view_count", "favorite_count", "coin_count", "reply_count"):
                    item.metadata[f"{key}_delta"] = max(0, item.metadata[key] - int(previous.get(key, 0)))
            else:
                item.metadata["growth_status"] = "baseline_saved"

        temp = path.with_suffix(path.suffix + ".tmp")
        temp.write_text(json.dumps(history, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temp.replace(path)

    @staticmethod
    def _observation(item: ContentItem, date: str) -> dict[str, int | str]:
        return {
            "date": date,
            **{key: int(item.metadata[key]) for key in ("view_count", "favorite_count", "coin_count", "reply_count")},
        }
