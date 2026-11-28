# Generation Review Log

**24 функції:11 accepted /13 rejected (54.2%).** Причини відхилень:6 оракул,6 новизна,1 assertion. Параметризована функція — один запис. Критерії зафіксовано `7178def`, рішення — `db11078` до mutation-прогонів. [Повні причини й оригінальні рядки](../reports/generation-review.json).

Рев’ю≈60 хв, доопрацювання R-01–R-05≈30 хв — підтверджені сумарні оцінки без пофункційної розбивки («н/р»).5 переписаних функцій дали13/13passed. Дублікати не переписувалися. Generated незмінний; mutation score стосується всього сирого набору, не лише accepted.

Для властивостей/винятків числовий оракул не потрібен. Accepted оцінюється за головним правилом; слабкі допоміжні перевірки зазначено окремо.

[HTML](../reports/generation-review.html) · [Сценарії](../reports/generated-test-guide.html) · [Переписані тести](../tests/rewritten/test_fx_rewritten.py).

| ID | Функція | Verdict | Критерій | Причина | Дія | Хв: рев’ю / переписування |
|---|---|---|---|---|---|---|
| G-01 | `test_mid_rate_is_ratio_of_eur_rates` | rejected | Оракул | Числовий еталон курсу обчислено з тієї самої runtime policy, що й реалізація. | Переписано як R-01. | н/р / н/р |
| G-02 | `test_mid_rate_same_currency_is_one` | accepted | Рівень assertion; Новизна | Незалежна властивість курсу валюти в себе:1; прямий API mid_rate у контролі не перевіряється. | Прийнято як є. | н/р / не було |
| G-03 | `test_mid_rate_inverse_pairs_multiply_to_one` | accepted | Рівень assertion; Новизна | Новий інваріант взаємності курсів. Не доводить абсолютну правильність: хибні обернені курси теж можуть пройти. | Прийнято як є. | н/р / не було |
| G-04 | `test_mid_rate_unknown_currency_raises` | accepted | Рівень assertion; Новизна | Нові перевірки винятків прямого mid_rate, зокрема двох невідомих валют; M-08 перевіряє quote. | Прийнято як є. | н/р / не було |
| G-05 | `test_quote_unknown_tier_raises` | rejected | Новизна | Невідомий тір у quote вже покрито M-08; інший рядок тіру не додає нового класу. | Дубль M-08. | н/р / не було |
| G-06 | `test_quote_unknown_currency_raises` | rejected | Новизна | Невідома вихідна валюта у quote вже покрита M-08. | Дубль M-08. | н/р / не було |
| G-07 | `test_quote_within_allowance_has_no_spread` | rejected | Новизна | Безкоштовна операція покрита M-02/M-03/M-05. Допоміжний gross через fx.mid_rate не є незалежним курсом. | Дубль M-02/M-03/M-05. | н/р / не було |
| G-08 | `test_quote_fields_are_echoed` | accepted | Оракул; Новизна | Вхідні значення — незалежний еталон echo-полів, amount новий. Допоміжні policy-ліміт і fx-курс не підтверджують обчислення. | Прийнято як є. | н/р / не було |
| G-09 | `test_quote_exactly_at_allowance_boundary_is_within` | rejected | Новизна | Точну межу вже перевіряють M-02 для всіх тірів і M-03. Тут лише tier1 та вхід із policy. | Дубль M-02/M-03. | н/р / не було |
| G-10 | `test_quote_zero_amount` | accepted | Оракул; Крайовий випадок; Новизна | Новий нульовий вхід; gross/spread/final звірено з незалежними нулями. | Прийнято як є. | н/р / не було |
| G-11 | `test_quote_over_allowance_charges_tier_spread` | rejected | Оракул | Тариф читається з тієї самої policy; суми повторюють формулу. Тарифний дефект може змінити й результат, і еталон. | Незалежний тариф уже покрито M-01. | н/р / не було |
| G-12 | `test_quote_used_allowance_pushes_over_limit` | rejected | Новизна | Перехід через ліміт із попереднім usage покрито M-04. Допоміжна ставка з policy не є незалежним тарифом. | Дубль M-04. | н/р / не було |
| G-13 | `test_quote_spread_override_applies_when_over` | accepted | Оракул; Новизна | Нова явно передана ставка 2.5 — незалежний оракул override. Допоміжна сума за q.gross не підтверджує сам gross. | Прийнято як є. | н/р / не було |
| G-14 | `test_quote_spread_override_zero_is_respected` | accepted | Оракул; Крайовий випадок; Новизна | Новий крайовий випадок override=0: він має відрізнятися від відсутньої ставки. | Прийнято як є. | н/р / не було |
| G-15 | `test_quote_spread_override_ignored_when_within_allowance` | accepted | Оракул; Новизна | Нове правило пріоритету безкоштовного allowance над override=5; очікуваний спред 0 задано явно. | Прийнято як є. | н/р / не було |
| G-16 | `test_partial_allowance_charges_only_excess_share` | rejected | Оракул | Основне очікуване копіює charged_share-формулу та тариф із policy; допоміжна нерівність цього не виправляє. | Переписано як R-02. | н/р / н/р |
| G-17 | `test_partial_allowance_with_exhausted_limit_charges_everything` | rejected | Оракул | Очікувана partial-сума обчислена з runtime тарифу та q.gross; потрібні незалежні числа. | Переписано як R-03. | н/р / н/р |
| G-18 | `test_partial_allowance_flag_no_effect_when_within` | accepted | Оракул; Новизна | Новий режим partial=True усередині ліміту; очікувані True і 0 задані явно. | Прийнято як є. | н/р / не було |
| G-19 | `test_partial_allowance_flag_off_charges_full_spread` | rejected | Рівень assertion | Назва обіцяє спред на всю суму, але перевірено лише partial<full; обидві суми можуть бути хибними. | Повна сума — M-06; partial — R-02. | н/р / не було |
| G-20 | `test_as_dict_contains_all_fields_and_rounds_floats` | accepted | Оракул; Новизна | Нова точність округлення перевірена фіксованими 1.234568 і 0.123457. Перелік полів через introspection лишається слабким. | Прийнято як є. | н/р / не було |
| G-21 | `test_as_dict_from_quote_roundtrip` | rejected | Новизна | From_currency і серіалізований final уже незалежно перевірено M-07; порівняння із власним q новизни не додає. | Дубль M-07. | н/р / не було |
| G-22 | `test_transfer_fee_formula` | rejected | Оракул | Flat/percent читаються з runtime policy, а total копіює формулу; незалежного тарифного еталона немає. | Переписано як R-04. | н/р / н/р |
| G-23 | `test_transfer_fee_zero_amount_is_flat_fee` | rejected | Оракул | Flat-комісія для нуля читається з тієї самої policy: неправильне значення стане й еталоном. | Переписано як R-05. | н/р / н/р |
| G-24 | `test_transfer_fee_unknown_type_raises` | accepted | Рівень assertion; Новизна | Новий для контролю API transfer_fee: невідомий тип має дати ValueError; числовий оракул не потрібен. | Прийнято як є. | н/р / не було |
