# LR9-CI-Latortsev
Автоматизация модульных тестов калькулятора (ЛР6) с GitHub Actions.
Запуск: python -m pytest test_calculator.py -v

## Инструкция запуска
1. Создай на GitHub **пустой публичный** репозиторий LR9-CI-Latortsev (без README, .gitignore и лицензии при создании).
2. Открой папку LR9_CI в VS Code, выполни локальную проверку: `bash run_tests.sh`.
3. В терминале этой папки выполни команды ниже. Замени URL на HTTPS-адрес репозитория Артёма (копируется кнопкой Code на GitHub).

```bash
git init
git add .
git commit -m "Add calculator tests and CI workflow"
git branch -M main
git remote add origin https://github.com/USERNAME/LR9-CI-Latortsev.git
git push -u origin main
```

При необходимости Git запросит авторизацию. Не публикуй пароль, токен или другие личные данные. Если git просит имя/email, настрой их для этого репозитория. В скрытом каталоге .github уже лежит YAML, добавлять его вручную не нужно.
4. Открой вкладку Actions, дождись результата. Сделай скриншоты репозитория, workflow, успешного задания и раскрытого шага Run pytest с итогами. Если запуск не прошёл, покажи ошибку.
