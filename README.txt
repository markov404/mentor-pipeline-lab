СЕМИНАР НАСТАВНИКА. ЛАБОРАТОРНАЯ РАБОТА
Марков Марк Дмитриевич

GitHub Actions -> GHCR -> Artifactory -> Docker Compose.

Основа: https://github.com/vladoky/pipeline-lab-students
Условия сохранены в ASSIGNMENT.txt и lesson1/, lesson2/.
Этот репозиторий содержит подготовленную версию решения и контрольные прогоны.

Приложение: app/app.py. Проверки: app/tests/ и scripts/smoke.py.
CI: .github/workflows/ci.yml. Полный цикл: .github/workflows/full-cycle.yml.
Отчёт: report/REPORT.txt. Журнал полного цикла: report/EXECUTION.txt.
Скриншоты и исходные результаты: report/evidence/.

Проверка без Docker:
  python -m pip install -r app/requirements-dev.txt
  python -m ruff check app scripts
  python -m pytest app/tests -v

Стенд Artifactory требует Docker и свободного места на диске:
  python scripts/init_local.py
  docker compose -p mentor-pipeline up -d
  python -m pip install playwright
  python -m playwright install chromium
  python scripts/registry_setup.py --browser

Нужен JFrog CLI в .tools/jf.exe (Windows) или .tools/jf (Linux).
Бесплатный JCR настраивается через веб-интерфейс; запуск принимает его EULA.
До запуска следует ознакомиться с условиями JCR в интерфейсе.

Выпуск и откат после успешного CI по соответствующим тегам:
  python scripts/release.py 1.0.0
  python scripts/release.py 1.0.1
  python scripts/release.py 1.0.0 --deploy-only

Образы берутся из ghcr.io/markov404/mentor-pipeline-lab через remote-кэш JCR.
Деплой использует docker-release-local, сборка при откате не выполняется.
Первый вход JCR: учебные admin / password. Новый локальный пароль сохраняется
в .local/registry-credentials.json. Ключи, пароли и настройки CLI исключены из Git.
Порты стенда привязаны к 127.0.0.1.

На маломощном компьютере полный стенд одновременно со Spark запускать не стоит.
Контрольный контейнерный прогон выполняется на временном Linux runner GitHub Actions.
