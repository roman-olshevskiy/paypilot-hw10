"""Згенеровані unit-тести для app/engines/fx.py.

Очікувані значення рахуються з констант policy під час виконання,
тому тести не залежать від конкретних чисел у політиці.
"""
import pytest

from app.engines import fx, policy

TIER = next(iter(policy.TIERS))
CURRENCIES = list(policy.RATES_TO_EUR)
CUR_A = CURRENCIES[0]
CUR_B = CURRENCIES[1] if len(CURRENCIES) > 1 else CURRENCIES[0]


def _allowance(tier=TIER):
    return policy.FX_FREE_MONTHLY_ALLOWANCE_EUR[tier]


def _eur(amount, cur):
    return amount * policy.RATES_TO_EUR[cur]


# ---------- mid_rate ----------

def test_mid_rate_is_ratio_of_eur_rates():
    expected = policy.RATES_TO_EUR[CUR_A] / policy.RATES_TO_EUR[CUR_B]
    assert fx.mid_rate(CUR_A, CUR_B) == pytest.approx(expected)


def test_mid_rate_same_currency_is_one():
    assert fx.mid_rate(CUR_A, CUR_A) == pytest.approx(1.0)


def test_mid_rate_inverse_pairs_multiply_to_one():
    assert fx.mid_rate(CUR_A, CUR_B) * fx.mid_rate(CUR_B, CUR_A) == pytest.approx(1.0)


@pytest.mark.parametrize("args", [("XXX", CUR_A), (CUR_A, "XXX"), ("XXX", "YYY")])
def test_mid_rate_unknown_currency_raises(args):
    with pytest.raises(ValueError, match="Unknown currency"):
        fx.mid_rate(*args)


# ---------- quote: validation ----------

def test_quote_unknown_tier_raises():
    with pytest.raises(ValueError, match="Unknown tier"):
        fx.quote(100, CUR_A, CUR_B, "no-such-tier")


def test_quote_unknown_currency_raises():
    with pytest.raises(ValueError, match="Unknown currency"):
        fx.quote(100, "XXX", CUR_B, TIER)


# ---------- quote: within allowance ----------

def test_quote_within_allowance_has_no_spread():
    q = fx.quote(1.0, CUR_A, CUR_B, TIER)
    assert _eur(1.0, CUR_A) <= _allowance()
    assert q.allowance_applied is True
    assert q.spread_pct == 0.0
    assert q.spread_amount == 0.0
    assert q.final_amount == pytest.approx(q.gross_amount)
    assert q.gross_amount == pytest.approx(1.0 * fx.mid_rate(CUR_A, CUR_B))


def test_quote_fields_are_echoed():
    q = fx.quote(5.0, CUR_A, CUR_B, TIER, allowance_used_eur=2.0)
    assert (q.from_currency, q.to_currency, q.amount, q.tier) == (CUR_A, CUR_B, 5.0, TIER)
    assert q.allowance_total_eur == _allowance()
    assert q.allowance_used_before_eur == 2.0
    assert q.mid_rate == pytest.approx(fx.mid_rate(CUR_A, CUR_B))


def test_quote_exactly_at_allowance_boundary_is_within():
    amount = _allowance()  # у валюті EUR-еквівалент
    amount_native = amount / policy.RATES_TO_EUR[CUR_A]
    q = fx.quote(amount_native, CUR_A, CUR_B, TIER)
    assert q.allowance_applied is True
    assert q.spread_amount == 0.0


def test_quote_zero_amount():
    q = fx.quote(0.0, CUR_A, CUR_B, TIER)
    assert q.gross_amount == 0.0
    assert q.spread_amount == 0.0
    assert q.final_amount == 0.0


# ---------- quote: allowance exceeded ----------

def _over_amount(extra_eur=1000.0, used=0.0):
    """Сума у CUR_A, що гарантовано перевищує ліміт."""
    return (_allowance() - used + extra_eur) / policy.RATES_TO_EUR[CUR_A]


def test_quote_over_allowance_charges_tier_spread():
    amount = _over_amount()
    q = fx.quote(amount, CUR_A, CUR_B, TIER)
    pct = policy.FX_SPREAD_PCT[TIER]
    assert q.allowance_applied is False
    assert q.spread_pct == pct
    assert q.spread_amount == pytest.approx(q.gross_amount * pct / 100.0)
    assert q.final_amount == pytest.approx(q.gross_amount - q.spread_amount)


def test_quote_used_allowance_pushes_over_limit():
    used = _allowance()  # ліміт вичерпано
    q = fx.quote(1.0, CUR_A, CUR_B, TIER, allowance_used_eur=used)
    assert q.allowance_applied is False
    assert q.spread_pct == policy.FX_SPREAD_PCT[TIER]


def test_quote_spread_override_applies_when_over():
    q = fx.quote(_over_amount(), CUR_A, CUR_B, TIER, spread_pct_override=2.5)
    assert q.spread_pct == 2.5
    assert q.spread_amount == pytest.approx(q.gross_amount * 0.025)


def test_quote_spread_override_zero_is_respected():
    q = fx.quote(_over_amount(), CUR_A, CUR_B, TIER, spread_pct_override=0.0)
    assert q.spread_pct == 0.0
    assert q.spread_amount == 0.0


def test_quote_spread_override_ignored_when_within_allowance():
    q = fx.quote(1.0, CUR_A, CUR_B, TIER, spread_pct_override=5.0)
    assert q.spread_pct == 0.0
    assert q.spread_amount == 0.0


# ---------- quote: partial allowance ----------

def test_partial_allowance_charges_only_excess_share():
    used = 0.0
    amount = _over_amount(extra_eur=_allowance() or 100.0, used=used)
    q = fx.quote(amount, CUR_A, CUR_B, TIER, allowance_used_eur=used,
                 partial_allowance=True)
    amount_eur = _eur(amount, CUR_A)
    charged_share = (amount_eur - (_allowance() - used)) / amount_eur
    pct = policy.FX_SPREAD_PCT[TIER]
    assert q.spread_amount == pytest.approx(q.gross_amount * charged_share * pct / 100.0)
    assert 0 < q.spread_amount < q.gross_amount * pct / 100.0


def test_partial_allowance_with_exhausted_limit_charges_everything():
    used = _allowance() + 50.0  # remaining clamps to 0
    q = fx.quote(10.0, CUR_A, CUR_B, TIER, allowance_used_eur=used,
                 partial_allowance=True)
    pct = policy.FX_SPREAD_PCT[TIER]
    assert q.spread_amount == pytest.approx(q.gross_amount * pct / 100.0)


def test_partial_allowance_flag_no_effect_when_within():
    q = fx.quote(1.0, CUR_A, CUR_B, TIER, partial_allowance=True)
    assert q.allowance_applied is True
    assert q.spread_amount == 0.0


def test_partial_allowance_flag_off_charges_full_spread():
    amount = _over_amount()
    full = fx.quote(amount, CUR_A, CUR_B, TIER)
    partial = fx.quote(amount, CUR_A, CUR_B, TIER, partial_allowance=True)
    assert partial.spread_amount < full.spread_amount


# ---------- FxQuote.as_dict ----------

def test_as_dict_contains_all_fields_and_rounds_floats():
    q = fx.FxQuote("A", "B", 1.0, 1.23456789, "t", 0.123456789,
                   1.0, 0.0, True, 1.0, 0.0, 1.0)
    d = q.as_dict()
    assert set(d) == set(fx.FxQuote.__dataclass_fields__)
    assert d["mid_rate"] == 1.234568
    assert d["spread_pct"] == 0.123457
    assert d["allowance_applied"] is True
    assert d["tier"] == "t"


def test_as_dict_from_quote_roundtrip():
    q = fx.quote(1.0, CUR_A, CUR_B, TIER)
    d = q.as_dict()
    assert d["from_currency"] == CUR_A
    assert d["final_amount"] == pytest.approx(q.final_amount, abs=1e-6)


# ---------- transfer_fee ----------

@pytest.mark.parametrize("ttype", list(policy.TRANSFER_FEES))
def test_transfer_fee_formula(ttype):
    flat, pct = policy.TRANSFER_FEES[ttype]
    amount = 1234.56
    r = fx.transfer_fee(amount, ttype)
    assert r["transfer_type"] == ttype
    assert r["amount_eur"] == amount
    assert r["flat_fee_eur"] == flat
    assert r["percent_fee"] == pct
    assert r["total_fee_eur"] == round(flat + amount * pct / 100.0, 2)


@pytest.mark.parametrize("ttype", list(policy.TRANSFER_FEES))
def test_transfer_fee_zero_amount_is_flat_fee(ttype):
    flat, _ = policy.TRANSFER_FEES[ttype]
    assert fx.transfer_fee(0.0, ttype)["total_fee_eur"] == round(flat, 2)


def test_transfer_fee_unknown_type_raises():
    with pytest.raises(ValueError, match="Unknown transfer type"):
        fx.transfer_fee(100.0, "no-such-type")
