"""Tests af tilbudssidens databehandling uden browser."""

import sys
import types
from pathlib import Path

APP = Path(__file__).resolve().parents[1] / "nemlig_tilbud" / "app"
sys.path.insert(0, str(APP))

# browser.py kræver selenium, som kun findes i add-on'en.
sys.modules.setdefault("browser", types.ModuleType("browser"))

import nemlig_tilbudsside as tilbud  # noqa: E402


def product(pid, price, original=None, lines=(), category="Kolonial"):
    return {"id": pid, "title": f"Vare {pid}", "price": price, "priceOriginal": original,
            "campaignLines": [{"text": t} for t in lines],
            "tracking": {"item_category": category}, "availability": {"type": "Available"}}


def offer(*args, **kwargs):
    return tilbud.normalise_product(product(*args, **kwargs), {"skarp_pris"}, {"Liste"})


def test_mix_discount_percent():
    ketchup = offer("1", 995, lines=["4 stk. 12,-"])
    assert ketchup["campaign"]["discount_percent"] is None
    assert ketchup["campaign"]["mix_discount_percent"] == 69.8
    assert tilbud.best_discount(ketchup) == {
        "percent": 69.8, "min_quantity": 4, "price_per_item": 3.0, "text": "4 stk. 12,-"}


def test_high_discounts_include_mix_but_not_wine():
    offers = [
        offer("1", 995, lines=["4 stk. 12,-"]),                                   # mix 69,8 %
        offer("2", 1500, original=3900),                                          # almindelig 61,5 %
        offer("3", 14995, lines=["Mix 2 stk. 99,90 kr."], category="Vin-og-spiritus"),
        offer("4", 2000, lines=["2 stk. 30,-"]),                                  # mix 25 %
    ]
    high = tilbud.high_discounts(offers, 50)
    assert [o["id"] for o in high] == ["1", "2"]
    assert high[0]["high_discount"]["min_quantity"] == 4
    assert high[1]["high_discount"] == {"percent": 61.5, "min_quantity": 1, "price_per_item": 15.0, "text": None}
