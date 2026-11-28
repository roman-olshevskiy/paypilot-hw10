# Одноразова генерація · результати

Модель: **claude-sonnet-5-5**. Час Claude Code: **35.089 с** (0.584817 хв). Вартість за Claude Code JSON: **USD0.1310112**, ліміт USD1.00. Витрата за балансом підтверджена: **USD0.13**; різниця з JSON узгоджується з округленням до цента. [Звірка](generation-billing-reconciliation.json).

| Набір | Функцій | Pytest-кейсів | Результат | Покриття fx.py |
|---|---|---|---|---|
| Контрольний | 8 | 20 | 20 passed | 80% |
| Generated | 24 | 32 | 32 passed | 100% |

Генерація одна; оригінал закомічено як `c1ebcc9` без редагування. Спроби Grep по policy.py і Bash заблоковано. Тести перевірено окремим штатним pytest після коміту. Runtime-import policy у generated не є незалежним оракулом: журнал рев’ю та mutation score тепер збережено:11 accepted/13 rejected, generated8/12.

[HTML](generation-report.html) · [Сирий generation.json](generation.json) · [JUnit](generated-pytest.xml) · [Порівняння покриття](coverage-comparison.json) · [Контрольний лог](coverage-manual.log) · [Generated-лог](coverage-generated.log).

| Generated pytest-кейс | Результат | Час, с |
|---|---|---|
| `test_mid_rate_is_ratio_of_eur_rates` | PASSED | 0.002 |
| `test_mid_rate_same_currency_is_one` | PASSED | 0.001 |
| `test_mid_rate_inverse_pairs_multiply_to_one` | PASSED | 0.001 |
| `test_mid_rate_unknown_currency_raises[args0]` | PASSED | 0.001 |
| `test_mid_rate_unknown_currency_raises[args1]` | PASSED | 0.002 |
| `test_mid_rate_unknown_currency_raises[args2]` | PASSED | 0.002 |
| `test_quote_unknown_tier_raises` | PASSED | 0.003 |
| `test_quote_unknown_currency_raises` | PASSED | 0.002 |
| `test_quote_within_allowance_has_no_spread` | PASSED | 0.001 |
| `test_quote_fields_are_echoed` | PASSED | 0.002 |
| `test_quote_exactly_at_allowance_boundary_is_within` | PASSED | 0.001 |
| `test_quote_zero_amount` | PASSED | 0.002 |
| `test_quote_over_allowance_charges_tier_spread` | PASSED | 0.002 |
| `test_quote_used_allowance_pushes_over_limit` | PASSED | 0.001 |
| `test_quote_spread_override_applies_when_over` | PASSED | 0.002 |
| `test_quote_spread_override_zero_is_respected` | PASSED | 0.002 |
| `test_quote_spread_override_ignored_when_within_allowance` | PASSED | 0.002 |
| `test_partial_allowance_charges_only_excess_share` | PASSED | 0.002 |
| `test_partial_allowance_with_exhausted_limit_charges_everything` | PASSED | 0.001 |
| `test_partial_allowance_flag_no_effect_when_within` | PASSED | 0.002 |
| `test_partial_allowance_flag_off_charges_full_spread` | PASSED | 0.001 |
| `test_as_dict_contains_all_fields_and_rounds_floats` | PASSED | 0.001 |
| `test_as_dict_from_quote_roundtrip` | PASSED | 0.001 |
| `test_transfer_fee_formula[internal]` | PASSED | 0.001 |
| `test_transfer_fee_formula[sepa]` | PASSED | 0.002 |
| `test_transfer_fee_formula[swift]` | PASSED | 0.002 |
| `test_transfer_fee_formula[card]` | PASSED | 0.003 |
| `test_transfer_fee_zero_amount_is_flat_fee[internal]` | PASSED | 0.002 |
| `test_transfer_fee_zero_amount_is_flat_fee[sepa]` | PASSED | 0.002 |
| `test_transfer_fee_zero_amount_is_flat_fee[swift]` | PASSED | 0.002 |
| `test_transfer_fee_zero_amount_is_flat_fee[card]` | PASSED | 0.002 |
| `test_transfer_fee_unknown_type_raises` | PASSED | 0.001 |

[Зрозумілий розбір усіх 24 сценаріїв](generated-test-guide.html).

[Журнал рев’ю всіх 24 функцій](generation-review.html):11 accepted,13 rejected; рев’ю≈60 хв, доопрацювання≈30 хв (сумарні оцінки).

[Результати mutation-прогонів](mutation-report.html).
