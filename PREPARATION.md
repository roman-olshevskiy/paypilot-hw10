# Технічна підготовка · довідка

Чинні результати й команди: [README](README.md) · [покажчик здачі](SUBMISSION.md).

Для вже налаштованого локального середовища:

~~~powershell
Set-Location D:\neoversity\paypilot-hw10
. .\tools\enter-hw10.ps1
python --version
claude --version
~~~

Loader додає Python/Claude до PATH поточного термінала й завантажує ключ із ignored `.env` без друку. Офлайн pytest і мутанти ключа не потребують. Нова генерація для відтворення не потрібна.

Початковий `no tests ran` у preparation.json належить порожній заготовці до написання тестів. Підготовку зафіксовано до baseline; модуль та `.claude/settings.json` генератора незмінні. Чинний контроль:8 функцій/20 кейсів.

[HTML-звіт контролю](reports/control-baseline-report.html). Повторний запуск зі звітом: `.\.venv\Scripts\python.exe tools/run_control_baseline.py`.
