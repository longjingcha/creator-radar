from datetime import datetime, timezone
from types import SimpleNamespace

from src.models import BilibiliConfig, SourceType
from src.scrapers.bilibili import BilibiliScraper


def _video(*, views=100, likes=10, coins=2):
    return {
        "bvid": "BV1test000001",
        "title": "AI创作实测",
        "desc": "实操过程和结果",
        "pubdate": 1798416000,
        "owner": {"name": "创作者"},
        "tname": "科技",
        "stat": {"view": views, "like": likes, "coin": coins, "reply": 3, "favorite": 4, "share": 5},
    }


def test_public_video_maps_to_horizon_item(tmp_path):
    scraper = BilibiliScraper(BilibiliConfig(enabled=True, snapshot_path=str(tmp_path / "snapshots.json")), None)
    item = scraper._to_item(_video())
    assert item is not None
    assert item.source_type == SourceType.BILIBILI
    assert item.title == "AI创作实测"
    assert item.metadata["view_count"] == 100
    assert item.profile == "ai-creator"


def test_snapshot_growth_requires_second_daily_observation(tmp_path, monkeypatch):
    monkeypatch.setattr("src.scrapers.bilibili.datetime", SimpleNamespace(
        now=lambda tz=None: datetime(2026, 12, 28, 6, tzinfo=timezone.utc),
        fromtimestamp=datetime.fromtimestamp,
    ))
    path = tmp_path / "snapshots.json"
    scraper = BilibiliScraper(BilibiliConfig(enabled=True, snapshot_path=str(path)), None)
    first = scraper._to_item(_video())
    scraper._apply_snapshots([first])
    assert first.metadata["growth_status"] == "baseline_saved"

    history = {"BV1test000001": [{"date": "2026-12-27", "view_count": 80, "favorite_count": 7, "coin_count": 1, "reply_count": 2}]}
    path.write_text(__import__("json").dumps(history), encoding="utf-8")
    second = scraper._to_item(_video(views=125, likes=14, coins=5))
    scraper._apply_snapshots([second])
    assert second.metadata["growth_status"] == "measured"
    assert second.metadata["view_count_delta"] == 45
    assert second.metadata["favorite_count_delta"] == 7
    assert second.metadata["coin_count_delta"] == 4
