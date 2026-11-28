"""Independent replacements for rejected generated rules; excluded from --set all.

Expected literals come from documented rates/fees, never runtime policy or output.
"""
import pytest

from app.engines import fx


# R-01 <- G-01. Сценарій: прямий валютний курс звіряється з фіксованими вимогами.
# Кроки: отримати EUR->USD, USD->GBP та CHF->PLN курс.
# Очікувано: наведені нижче незалежні значення; абсолютний допуск 1e-12.
@pytest.mark.parametrize("source,target,expected_rate", [
    ("EUR", "USD", 1.0869565217391304),
    ("USD", "GBP", 0.7863247863247863),
    ("CHF", "PLN", 4.565217391304348),
])
def test_r01_mid_rate_matches_fixed_rate_requirements(source, target, expected_rate):
    assert fx.mid_rate(source, target) == pytest.approx(expected_rate, rel=0, abs=1e-12)


# R-02 <- G-16. Сценарій: tier2 сплачує спред лише на EUR200 перевищення.
# Передумови: allowance EUR1000 не використано, EUR1200->USD, partial=True.
# Очікувано: gross=1304.3478260869565, spread=1.9565217391304348,
# final=1302.391304347826 USD; значення задані незалежно від реалізації.
def test_r02_partial_allowance_charges_fixed_excess_amount():
    quote = fx.quote(1200, "EUR", "USD", "tier2", partial_allowance=True)
    assert quote.allowance_applied is False
    assert quote.spread_pct == 0.9
    assert quote.gross_amount == pytest.approx(1304.3478260869565, rel=0, abs=1e-8)
    assert quote.spread_amount == pytest.approx(1.9565217391304348, rel=0, abs=1e-8)
    assert quote.final_amount == pytest.approx(1302.391304347826, rel=0, abs=1e-8)


# R-03 <- G-17. Сценарій: раніше вичерпаний allowance не віднімається повторно.
# Передумови: tier2, usage EUR1050, EUR10->USD, partial=True.
# Очікувано: спред на всю суму; gross=10.869565217391305,
# spread=0.09782608695652174, final=10.771739130434783 USD.
def test_r03_exhausted_partial_allowance_charges_fixed_full_spread():
    quote = fx.quote(10, "EUR", "USD", "tier2", allowance_used_eur=1050,
                     partial_allowance=True)
    assert quote.allowance_applied is False
    assert quote.spread_pct == 0.9
    assert quote.gross_amount == pytest.approx(10.869565217391305, rel=0, abs=1e-8)
    assert quote.spread_amount == pytest.approx(0.09782608695652174, rel=0, abs=1e-8)
    assert quote.final_amount == pytest.approx(10.771739130434783, rel=0, abs=1e-8)


# R-04 <- G-22. Сценарій: комісія EUR1234.56 відповідає фіксованим тарифам.
# Кроки: окремо отримати internal/sepa/swift/card комісії.
# Очікувано: total відповідно EUR0/0.35/18.70/14.81;
# fixed/percent поля також звіряються з константами вимог.
@pytest.mark.parametrize("transfer_type,flat,pct,total", [
    ("internal", 0.0, 0.0, 0.0),
    ("sepa", 0.35, 0.0, 0.35),
    ("swift", 15.0, 0.3, 18.70),
    ("card", 0.0, 1.2, 14.81),
])
def test_r04_transfer_fee_matches_fixed_tariff(transfer_type, flat, pct, total):
    result = fx.transfer_fee(1234.56, transfer_type)
    assert result["transfer_type"] == transfer_type
    assert result["amount_eur"] == 1234.56
    assert result["flat_fee_eur"] == flat
    assert result["percent_fee"] == pct
    assert result["total_fee_eur"] == total


# R-05 <- G-23. Сценарій: за нульової суми лишається лише фіксована комісія.
# Кроки: отримати кожний тип комісії для EUR0.
# Очікувано: internal=0, sepa=0.35, swift=15, card=0 EUR.
@pytest.mark.parametrize("transfer_type,expected_total", [
    ("internal", 0.0), ("sepa", 0.35), ("swift", 15.0), ("card", 0.0),
])
def test_r05_zero_amount_fee_matches_fixed_flat_charge(transfer_type, expected_total):
    assert fx.transfer_fee(0, transfer_type)["total_fee_eur"] == expected_total
