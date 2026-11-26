import json
import os
from pathlib import Path
from typing import List

try:
    from src.copywriter import build_curator_tweet, calc_x_weighted_length
    from src.rakuten_client import fetch_candidate_items
except ModuleNotFoundError:
    from copywriter import build_curator_tweet, calc_x_weighted_length
    from rakuten_client import fetch_candidate_items

BASE_DIR = Path(__file__).resolve().parent.parent
SENT_FILE = BASE_DIR / "data" / "sent_items.json"

def load_sent() -> List[str]:
    if not SENT_FILE.exists():
        return []
    try:
        data = json.loads(SENT_FILE.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except Exception:
        return []

def save_sent(ids: List[str]) -> None:
    SENT_FILE.parent.mkdir(parents=True, exist_ok=True)
    SENT_FILE.write_text(json.dumps(ids, ensure_ascii=False, indent=2), encoding="utf-8")

def main() -> None:
    auto_post = os.getenv("ENABLE_AUTO_POST", "false").strip().lower() == "true"
    items = fetch_candidate_items()
    sent = load_sent()
    target = next((x for x in items if x["itemId"] not in sent), None)
    if not target:
        print("All mock items already processed.")
        return
    draft = build_curator_tweet(target)
    weight = calc_x_weighted_length(draft)
    print(f"\nPreview (weight {weight}/280, auto_post={auto_post}):\n" + "-" * 40)
    print(draft)
    print("-" * 40)
    sent.append(target["itemId"])
    save_sent(sent)

if __name__ == "__main__":
    main()
