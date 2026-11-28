# Control baseline · pytest report

**20 cases: 20 passed, 0 failed, 0 errors, 0 skipped** · 8 test functions.

Started (UTC): 2026-11-28T15:41:47.377887+00:00  
Finished (UTC): 2026-11-28T15:41:49.092557+00:00  
Interpreter: `D:\neoversity\paypilot-hw10\.venv\Scripts\python.exe`  
Python: 3.12.14 · pytest exit: 0 · process wall time: 1.708 s.

This is real pytest output on the original module; runtime is not human authoring/review time. No Claude Code/API generation was performed.

[HTML report](control-baseline-report.html) · [JUnit XML](control-baseline-20261128T154147377887Z-500195/pytest.xml) · [Full console log](control-baseline-20261128T154147377887Z-500195/pytest.log) · [Run manifest](control-baseline-20261128T154147377887Z-500195/run.json) · [Test scenarios](../tests/manual/test_fx_manual.py).

| Test case | Result | Time, s |
|---|---|---|
| `test_spread_matches_tier_when_monthly_allowance_is_exceeded[tier1-1.5]` | PASSED | 0.003000 |
| `test_spread_matches_tier_when_monthly_allowance_is_exceeded[tier2-0.9]` | PASSED | 0.001000 |
| `test_spread_matches_tier_when_monthly_allowance_is_exceeded[tier3-0.5]` | PASSED | 0.002000 |
| `test_exact_monthly_allowance_is_free_for_each_tier[tier1-500]` | PASSED | 0.002000 |
| `test_exact_monthly_allowance_is_free_for_each_tier[tier2-1000]` | PASSED | 0.002000 |
| `test_exact_monthly_allowance_is_free_for_each_tier[tier3-5000]` | PASSED | 0.002000 |
| `test_tier2_allowance_boundary_is_inclusive[999.99-True-0]` | PASSED | 0.003000 |
| `test_tier2_allowance_boundary_is_inclusive[1000.0-True-0]` | PASSED | 0.002000 |
| `test_tier2_allowance_boundary_is_inclusive[1000.01-False-0.9]` | PASSED | 0.003000 |
| `test_previous_monthly_usage_counts_towards_allowance[10-True-0]` | PASSED | 0.002000 |
| `test_previous_monthly_usage_counts_towards_allowance[11-False-0.9]` | PASSED | 0.004000 |
| `test_conversion_uses_documented_currency_rates[92-EUR-USD-100]` | PASSED | 0.003000 |
| `test_conversion_uses_documented_currency_rates[100-USD-EUR-92]` | PASSED | 0.002000 |
| `test_conversion_uses_documented_currency_rates[100-GBP-EUR-117]` | PASSED | 0.002000 |
| `test_conversion_uses_documented_currency_rates[23-CHF-PLN-105]` | PASSED | 0.002000 |
| `test_tier2_spread_is_deducted_from_converted_amount` | PASSED | 0.002000 |
| `test_quote_dictionary_exposes_the_documented_result_fields` | PASSED | 0.002000 |
| `test_unknown_currency_or_tier_is_rejected[XXX-USD-tier1-Unknown currency: XXX]` | PASSED | 0.003000 |
| `test_unknown_currency_or_tier_is_rejected[EUR-XXX-tier1-Unknown currency: XXX]` | PASSED | 0.002000 |
| `test_unknown_currency_or_tier_is_rejected[EUR-USD-unknown-Unknown tier: unknown]` | PASSED | 0.002000 |

Test-file SHA256: `ff4262e58c0583159ec25576fd30099e9b496c569cd8cb87fa01ad45b8a38566`.
