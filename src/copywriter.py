import random
import re
import unicodedata
from typing import Dict, Optional

HOOKS = [
    "夕方目が重くなる人、使い捨てから変えるだけで夜の回復力が違う。",
    "毎日使うものこそ投資価値あり。腰・目・肩の疲れ方が一気に変わる。",
    "同じ商品でも還元率とクーポン差で数千円変わるから、条件見て選ぶのが正解。",
]

CTAS = [
    "今すぐチェック👇",
    "還元条件と在庫をここで確認👇",
]

def calc_x_weighted_length(text: str) -> int:
    url_pattern = re.compile(r"https?://\S+")
    urls = url_pattern.findall(text)
    rest = url_pattern.sub("", text)
    weight = len(urls) * 23
    for ch in rest:
        weight += 2 if unicodedata.east_asian_width(ch) in ("F", "W", "A") else 1
    return weight

def hide_model_number(raw_name: str, max_chars: int = 18) -> str:
    cleaned = re.sub(r"【.*?】|［.*?］|\[.*?\]", "", raw_name).strip()
    cleaned = re.sub(r"\b[A-Za-z0-9]+-[A-Za-z0-9-]+\b", "", cleaned)
    cleaned = re.sub(r"\b[A-Z]{2,}[0-9]{2,}[A-Za-z0-9]*\b", "", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    if len(cleaned) <= max_chars:
        return cleaned
    truncated = cleaned[:max_chars]
    last_space = truncated.rfind(" ")
    if last_space >= 10:
        truncated = truncated[:last_space]
    return truncated.rstrip(" ・/、,") + "…"

def build_curator_tweet(item: Dict, custom_hook: Optional[str] = None) -> str:
    hook = custom_hook or random.choice(HOOKS)
    cta = random.choice(CTAS)
    price = int(item["itemPrice"])
    net_price = int(item["net_price"])
    rate = int(item.get("pointRate", 1))
    rating = item.get("reviewAverage", 4.5)
    url = item["affiliateUrl"]
    coupon = "🎫 クーポン・高還元あり\n" if item.get("has_coupon") else ""
    for limit in (18, 14, 11):
        name = hide_model_number(item["itemName"], max_chars=limit)
        tweet = (
            f"💡【QOL爆上げ・厳選アイテム】\n{hook}\n\n"
            f"📌 {name}\n⭐ {rating} / 実質約 {net_price:,}円（通常 {price:,}円・{rate}倍）\n"
            f"{coupon}{cta}\n{url}\n\n#PR #買ってよかったもの"
        )
        if calc_x_weighted_length(tweet) <= 230:
            return tweet
    return tweet
