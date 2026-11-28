# ДЗ №10 · Навігація здачі

Статус: [PR№1 відкрито](https://github.com/roman-olshevskiy/paypilot-hw10/pull/1); після merge комплект готовий до здачі. У LMS ще не надіслано.

1. [AI Adoption Impact Report](ai-adoption-impact-report.md): числа, ціна,7 рядків рішення й залишковий ризик.
2. [Контрольний](tests/manual/test_fx_manual.py), [оригінальний generated](tests/generated/test_fx_generated.py), [переписаний](tests/rewritten/test_fx_rewritten.py) набори.
3. [12 мутантів](mutants.toml), [критерії](prompts/review-criteria.md), [промпт](prompts/generation-prompt.md), зафіксовані до генерації.
4. [Сира генерація](reports/generation.json), [три первинні mutation-звіти](reports/mutation-comparison.json), [покриття](reports/coverage-comparison.json).
5. [Журнал усіх 24 функцій](docs/generation-review-log.md), [генерація/білінг](reports/generation-billing-reconciliation.json), [час](reports/time-summary.json).
6. [Узагальнений шаблон](ai-adoption-impact-report.generic.md), [перевірка свіжого клону](reports/clean-clone-check.json), [команди](README.md#відтворити-без-оплати).

Після публікації main: [посилання для LMS](https://github.com/roman-olshevskiy/paypilot-hw10). Історію вимірювальних комітів зберегти без squash/rebase.
