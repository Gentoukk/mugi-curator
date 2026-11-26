import os
from typing import Dict, List

MOCK_ITEMS: List[Dict] = [
    {
        "itemId": "mock:100001",
        "itemName": "高機能メッシュオフィスチェア ランバーサポート付き ERGO-X200 ブラック",
        "itemPrice": 39800,
        "pointRate": 20,
        "reviewAverage": 4.6,
        "has_coupon": True,
        "affiliateUrl": "[https://example.com/aff/mock-chair-1](https://example.com/aff/mock-chair-1)",
    },
    {
        "itemId": "mock:100002",
        "itemName": "人間工学設計 昇降式モニターアーム デュアル対応 ARM-PRO99 シルバー",
        "itemPrice": 24800,
        "pointRate": 10,
        "reviewAverage": 4.5,
        "has_coupon": True,
        "affiliateUrl": "[https://example.com/aff/mock-arm-2](https://example.com/aff/mock-arm-2)",
    },
]

def enrich_pricing(item: Dict) -> Dict:
    price = int(item["itemPrice"])
    point_rate = int(item.get("pointRate", 1))
    saved_amount = int(price * (point_rate / 100))
    enriched = dict(item)
    enriched["saved_amount"] = saved_amount
    enriched["net_price"] = max(0, price - saved_amount)
    return enriched

def fetch_candidate_items() -> List[Dict]:
    app_id = os.getenv("RAKUTEN_APPLICATION_ID", "").strip()
    if not app_id or app_id.startswith("your_"):
        print("[Mock Mode] Using sample items.")
        return [enrich_pricing(i) for i in MOCK_ITEMS]
    return [enrich_pricing(i) for i in MOCK_ITEMS]
