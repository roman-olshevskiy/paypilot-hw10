"""Ручний baseline L11 (крок 1). Пишіть тести тут, асистента не відкривайте.

Модуль під тестом: app/engines/fx.py — функція fx.quote(...).
Очікувані значення беріть із таблиці тарифів app/engines/policy.py,
а не з виводу самої функції.

    fx.quote(amount, from_currency, to_currency, tier, allowance_used_eur=0.0)
    tier: "tier1" | "tier2" | "tier3"
    повертає FxQuote: spread_pct, allowance_applied, gross_amount,
                      spread_amount, final_amount, ...
"""
import pytest

from app.engines import fx


# M-01. Сценарій: тарифний спред після перевищення місячного ліміту.
# Передумови: місячний ліміт не використано; сума EUR6000 перевищує ліміт кожного тіру.
# Кроки: окремо для tier1, tier2 і tier3 отримати котирування EUR6000 -> USD.
# Очікувано: спред відповідно 1.5%, 0.9%, 0.5%; allowance_applied=False.
@pytest.mark.parametrize("tier,expected_spread", [
    ("tier1", 1.5), ("tier2", 0.9), ("tier3", 0.5),
])
def test_spread_matches_tier_when_monthly_allowance_is_exceeded(tier, expected_spread):
    quote = fx.quote(6000, "EUR", "USD", tier)
    assert quote.spread_pct == expected_spread
    assert quote.allowance_applied is False


# M-02. Сценарій: операція рівно на місячному ліміті без спреду.
# Передумови: раніше використаний ліміт дорівнює нулю.
# Кроки: для tier1/tier2/tier3 отримати EUR->EUR котирування на EUR500/1000/5000.
# Очікувано: allowance_total_eur=500/1000/5000 відповідно; allowance_applied=True;
# spread_pct=0, spread_amount=0; кінцева сума дорівнює початковій.
@pytest.mark.parametrize("tier,allowance", [
    ("tier1", 500), ("tier2", 1000), ("tier3", 5000),
])
def test_exact_monthly_allowance_is_free_for_each_tier(tier, allowance):
    quote = fx.quote(allowance, "EUR", "EUR", tier)
    assert quote.allowance_total_eur == allowance
    assert quote.allowance_applied is True
    assert quote.spread_pct == 0
    assert quote.spread_amount == 0
    assert quote.final_amount == allowance


# M-03. Сценарій: перевірка значень до, на та після межі tier2 EUR1000.
# Передумови: tier2, місячний ліміт раніше не використовувався.
# Кроки: окремо отримати котирування EUR999.99, EUR1000.00 і EUR1000.01 -> USD.
# Очікувано: для перших двох allowance_applied=True і spread_pct=0;
# для EUR1000.01 allowance_applied=False і spread_pct=0.9.
@pytest.mark.parametrize("amount,free,spread", [
    (999.99, True, 0), (1000.00, True, 0), (1000.01, False, 0.9),
])
def test_tier2_allowance_boundary_is_inclusive(amount, free, spread):
    quote = fx.quote(amount, "EUR", "USD", "tier2")
    assert quote.allowance_applied is free
    assert quote.spread_pct == spread


# M-04. Сценарій: попередні операції враховуються при перевірці ліміту.
# Передумови: tier2, уже використано EUR990 із місячних EUR1000.
# Кроки: незалежно отримати EUR->EUR котирування на EUR10 та EUR11 із usage=990.
# Очікувано: allowance_used_before_eur=990 в обох; EUR10 без спреду та з allowance;
# EUR11 зі спредом 0.9% та allowance_applied=False.
@pytest.mark.parametrize("amount,free,spread", [(10, True, 0), (11, False, 0.9)])
def test_previous_monthly_usage_counts_towards_allowance(amount, free, spread):
    quote = fx.quote(amount, "EUR", "EUR", "tier2", allowance_used_eur=990)
    assert quote.allowance_used_before_eur == 990
    assert quote.allowance_applied is free
    assert quote.spread_pct == spread


# M-05. Сценарій: конвертація за документованими курсами без спреду.
# Передумови: tier1, ліміт не використано; усі суми менші за EUR500 в еквіваленті.
# Кроки: окремо конвертувати EUR92->USD, USD100->EUR, GBP100->EUR, CHF23->PLN.
# Очікувано: gross_amount і final_amount відповідно 100 USD, 92 EUR, 117 EUR, 105 PLN;
# spread_amount=0; абсолютний допуск числового порівняння 1e-8.
@pytest.mark.parametrize("amount,source,target,expected_gross", [
    (92, "EUR", "USD", 100),
    (100, "USD", "EUR", 92),
    (100, "GBP", "EUR", 117),
    (23, "CHF", "PLN", 105),
])
def test_conversion_uses_documented_currency_rates(amount, source, target, expected_gross):
    quote = fx.quote(amount, source, target, "tier1")
    assert quote.gross_amount == pytest.approx(expected_gross, rel=0, abs=1e-8)
    assert quote.spread_amount == 0
    assert quote.final_amount == pytest.approx(expected_gross, rel=0, abs=1e-8)


# M-06. Сценарій: спред відраховується з конвертованої суми понад ліміт.
# Передумови: tier2, ліміт не використано, USD1=EUR0.92; спред понад ліміт 0.9%.
# Кроки: отримати котирування EUR1200 -> USD.
# Очікувано: spread_pct=0.9; gross_amount=1304.3478260869565 USD;
# spread_amount=11.73913043478261 USD; final_amount=1292.608695652174 USD (допуск 1e-8).
def test_tier2_spread_is_deducted_from_converted_amount():
    # EUR1200 -> USD at USD1 = EUR0.92, with a 0.9% spread on the full amount.
    quote = fx.quote(1200, "EUR", "USD", "tier2")
    assert quote.spread_pct == 0.9
    assert quote.gross_amount == pytest.approx(1304.3478260869565, rel=0, abs=1e-8)
    assert quote.spread_amount == pytest.approx(11.73913043478261, rel=0, abs=1e-8)
    assert quote.final_amount == pytest.approx(1292.608695652174, rel=0, abs=1e-8)


# M-07. Сценарій: котирування серіалізується в словник з очікуваними полями.
# Передумови: tier1, ліміт не використано.
# Кроки: отримати котирування EUR100 -> USD і викликати as_dict().
# Очікувано: словник має рівно 12 полів, перелічених нижче; валюти EUR/USD, tier1;
# gross_amount=108.695652, spread_amount=0, final_amount=108.695652.
def test_quote_dictionary_exposes_the_documented_result_fields():
    result = fx.quote(100, "EUR", "USD", "tier1").as_dict()
    assert set(result) == {
        "from_currency", "to_currency", "amount", "mid_rate", "tier", "spread_pct",
        "allowance_total_eur", "allowance_used_before_eur", "allowance_applied",
        "gross_amount", "spread_amount", "final_amount",
    }
    assert result["from_currency"] == "EUR"
    assert result["to_currency"] == "USD"
    assert result["tier"] == "tier1"
    assert result["gross_amount"] == 108.695652
    assert result["spread_amount"] == 0
    assert result["final_amount"] == 108.695652


# M-08. Сценарій: невідома валюта або тір відхиляються явно.
# Передумови: сума 100; кожен набір параметрів перевіряється незалежно.
# Кроки: отримати котирування для XXX->USD/tier1, EUR->XXX/tier1 і EUR->USD/unknown.
# Очікувано: ValueError з повідомленням Unknown currency: XXX для перших двох;
# для третього — Unknown tier: unknown.
@pytest.mark.parametrize("source,target,tier,message", [
    ("XXX", "USD", "tier1", "Unknown currency: XXX"),
    ("EUR", "XXX", "tier1", "Unknown currency: XXX"),
    ("EUR", "USD", "unknown", "Unknown tier: unknown"),
])
def test_unknown_currency_or_tier_is_rejected(source, target, tier, message):
    with pytest.raises(ValueError, match=message):
        fx.quote(100, source, target, tier)
