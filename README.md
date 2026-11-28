# ДЗ №10 · AI Adoption Impact Report

Статус: [PR№1 відкрито](https://github.com/roman-olshevskiy/paypilot-hw10/pull/1); очікується merge зі збереженням історії та здача в LMS.

Контрольний набір: **12/12** убитих мутантів; generated: **8/12**, об’єднаний: **12/12**. Рядкове покриття 80% проти 100%. Generated пропускає тарифні значення й ліміт tier2. Людський час 60 хв проти≈90 хв; одна генерація 35.089 с, підтверджена витратаUSD0.13.

- [Основний звіт](ai-adoption-impact-report.md) · [узагальнений шаблон](ai-adoption-impact-report.generic.md).
- [Артефакти здачі](SUBMISSION.md).
- [Mutation-порівняння](reports/mutation-report.html) · [первинні звіти](reports/mutation-comparison.json).
- [Рев’ю всіх 24 функцій](reports/generation-review.html) · [сценарії](reports/generated-test-guide.html).
- [Свіжий клон](reports/clean-clone-check.json) · [білінг](reports/generation-billing-reconciliation.json).

## Відтворити без оплати

Python3.11+; у вимірі використано 3.12.14. Створіть окреме середовище та встановіть requirements. Активація не потрібна:

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest tests/manual
.\.venv\Scripts\python.exe -m pytest tests/generated
.\.venv\Scripts\python.exe -m pytest tests/rewritten
.\.venv\Scripts\python.exe tools/run_mutants.py --set all
~~~

У свіжому клоні потрібен доступний Python; системний псевдонім Windows Store не замінює інтерпретатор. Набори manual/generated/rewritten мають 20/32/13 кейсів відповідно. Native all включає лише manual+generated. Mutation runner використовує тимчасові копії, оригінальний модуль не редагує.

Нову генерацію для відтворення не запускати. Наявний `reports/generation.json` — результат єдиного дозволеного запуску. API-ключі й `.env` не потрібні для pytest/mutants та не входять у Git.

## Історія

База кіта `d6c471a`; контроль `fd22ba5`; мутанти `7a1d4c7`; критерії/промпт `7178def`; генерація `c1ebcc9`; рев’ю `db11078`; переписане `babf075`. Для збереження перевірюваного порядку PR зливати **merge-комітом без squash/rebase**.

[Оригінальний README кіта](sources/L11-README.md) · [початкова технічна підготовка](PREPARATION.md). Плани й ранні нотатки описують відповідні етапи; чинні результати — у звіті та первинних captures. Похибка часу й різний контекст процесів явно описані у звіті.
