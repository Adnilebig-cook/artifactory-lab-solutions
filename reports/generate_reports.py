from __future__ import annotations

import base64
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPORTS = ROOT / "reports"
RAW = REPORTS / "raw"
IMG = REPORTS / "img"
REPO = "https://github.com/Adnilebig-cook/artifactory-lab-solutions"
PASSWORD = "ArtifactoryLab2026!"


def read_text(path: Path) -> str:
    data = path.read_bytes()
    for enc in ("utf-8-sig", "utf-8", "utf-16", "cp1251"):
        try:
            text = data.decode(enc)
            if "\x00" not in text:
                return text.replace("\r\n", "\n").replace("\r", "\n")
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace").replace("\r\n", "\n").replace("\r", "\n")


def raw(name: str) -> str:
    return read_text(RAW / name).strip("\n")


def code(text: str) -> str:
    return f'<pre class="code">{html.escape(text)}</pre>'


def out(name: str, caption: str | None = None) -> str:
    text = raw(name)
    cap = f'<div class="caption">{caption}</div>' if caption else ""
    return f'<div class="out">{cap}{code(text)}</div>'


def fileblock(rel: str, caption: str | None = None) -> str:
    text = read_text(ROOT / rel).strip("\n")
    cap = f'<div class="caption">{html.escape(caption)}</div>' if caption else ""
    return f'<div class="out">{cap}{code(text)}</div>'


def img(name: str, caption: str | None = None) -> str:
    p = IMG / name
    b64 = base64.b64encode(p.read_bytes()).decode("ascii")
    cap = f"<figcaption>{html.escape(caption)}</figcaption>" if caption else ""
    return f'<figure><img src="data:image/png;base64,{b64}" alt="{html.escape(name)}">{cap}</figure>'


def p(text: str) -> str:
    return f"<p>{text}</p>"


def note(text: str) -> str:
    return f'<div class="note">{text}</div>'


sections_dz1: list[tuple[str, str, str]] = []

sections_dz1.append(("t01", "Задание 1. Запуск стенда", (
    p("Запустил стенд из <code>docker-compose.yml</code> (Artifactory OSS и PostgreSQL 16):")
    + code("docker compose up -d")
    + p("Проверил контейнеры:")
    + code("docker compose ps")
    + out("01-docker-compose-ps.txt", "Вывод docker compose ps")
    + p("Оба контейнера в статусе <code>healthy</code>.")
)))

sections_dz1.append(("t02", "Задание 2. Проверка готовности сервиса", (
    p("Health-endpoint вернул 200 и JSON со статусами:")
    + code("curl -i http://localhost:8082/router/api/v1/system/health")
    + out("02-health.txt", "Ответ health-endpoint")
    + p("UI тоже отвечает 200:")
    + code('curl -o /dev/null -w "%{http_code}\\n" http://localhost:8082/ui/')
    + out("02-ui-code.txt", "HTTP-код UI")
    + p("Версия Artifactory: OSS <code>7.161.26</code>.")
)))

sections_dz1.append(("t03", "Задание 3. Вход в интерфейс и смена пароля", (
    p("Залогинился под <code>admin</code>. В мастере задал новый пароль <code>ArtifactoryLab2026!</code>, остальные шаги пропустил.")
    + p("Главный экран после входа:")
    + img("task03-main.png", "Главный экран Artifactory")
    + p("Проверил пароль через API:")
    + code("curl -u admin:<пароль> http://localhost:8081/artifactory/api/repositories")
    + p("Новый пароль даёт 200, старый <code>password</code> даёт 401.")
)))

sections_dz1.append(("t04", "Задание 4. Создание репозитория в интерфейсе", (
    p("В <strong>Administration → Repositories → Create a Repository → Local</strong> выбрал <strong>Generic</strong> и создал <code>myapp-local</code>.")
    + p("В списке видны <code>example-repo-local</code> и <code>myapp-local</code>.")
    + img("task04-repositories.png", "Список репозиториев")
)))

sections_dz1.append(("t05", "Задание 5. Список репозиториев через API", (
    p("Запросил список репозиториев:")
    + code("curl -u admin:<пароль> http://localhost:8081/artifactory/api/repositories")
    + out("05-repositories-api.json", "JSON-список репозиториев")
    + p("<code>myapp-local</code> в ответе есть.")
    + p("Попытка создать репозиторий через API вернула сообщение Pro:")
    + out("05-create-api-test.txt", "Ответ на попытку создать репозиторий через API")
)))

sections_dz1.append(("t06", "Задание 6. Сборка приложения и архива", (
    p("Создал <code>myapp</code> с <code>main.py</code> и <code>VERSION</code> (1.0.0), упаковал:")
    + code("tar -czf myapp-1.0.0.tar.gz -C myapp .")
    + p("Проверил архив:")
    + code("tar -tzf myapp-1.0.0.tar.gz")
    + out("06-tar-list.txt", "Размер архива и его содержимое")
    + p("В архиве <code>./main.py</code> и <code>./VERSION</code>.")
)))

sections_dz1.append(("t07", "Задание 7. Публикация артефакта", (
    p("Вписал пароль в <code>upload.sh</code> и загрузил архив:")
    + fileblock("task07-upload/upload.sh", "upload.sh")
    + code("./upload.sh")
    + out("07-upload.json", "Ответ Artifactory")
    + p("SHA-256 архива: <code>807496cd168bcc06af82e9eea8270d052d10ac547f08ec68245b898b53c19dac</code>.")
)))

sections_dz1.append(("t08", "Задание 8. Артефакт в веб-интерфейсе", (
    p("Открыл файл в <strong>Artifactory → Artifacts → myapp-local → myapp → 1.0.0</strong>. На вкладке <strong>General</strong> видны размер, автор и checksums.")
    + img("task08-artifact.png", "Панель файла с контрольными суммами")
    + p("SHA-256 совпадает с ответом API. Скриншот сделан до очистки в pro01.")
)))

sections_dz1.append(("t09", "Задание 9. Скачивание артефакта", (
    p("Скачал архив обратно:")
    + code("curl -u admin:<пароль> -O http://localhost:8081/artifactory/myapp-local/myapp/1.0.0/myapp-1.0.0.tar.gz")
    + out("09-ls.txt", "Скачанный файл")
    + p("Файл появился в <code>task09-download</code>.")
)))

sections_dz1.append(("t10", "Задание 10. Проверка целостности (SHA-256)", (
    p("Сравнил SHA-256 локально и в API:")
    + code("shasum -a 256 myapp-1.0.0.tar.gz")
    + out("10-sha256.txt", "Локальная сумма и сумма из API")
    + p("Суммы совпали.")
    + p("Дополнительно проверил шаг 3: добавил в файл мусор, сумма изменилась. Удалил файл, скачал заново, сумма вернулась. Для этого временно вернул 1.0.0 в репозиторий, потом удалил.")
    + out("10-experiment.txt", "Эксперимент с подменой файла")
)))

sections_dz1.append(("t11", "Задание 11. Выпуск новой версии 1.0.1", (
    p("Изменил приложение, собрал <code>myapp-1.0.1.tar.gz</code> и загрузил:")
    + code("curl -u admin:<пароль> -T myapp-1.0.1.tar.gz http://localhost:8081/artifactory/myapp-local/myapp/1.0.1/myapp-1.0.1.tar.gz")
    + out("11-upload-1.0.1.json", "Ответ на публикацию 1.0.1")
    + p("В дереве две версии:")
    + img("task11-two-versions.png", "Версии 1.0.0 и 1.0.1")
    + p("SHA-256 версий разный: <code>807496cd…</code> у 1.0.0 и <code>859b068e…</code> у 1.0.1.")
)))

sections_dz1.append(("t12", "Задание 12. Паспорт артефакта", (
    p("Информация о файле:")
    + code("curl -s -u admin:<пароль> http://localhost:8081/artifactory/api/storage/myapp-local/myapp/1.0.0/myapp-1.0.0.tar.gz")
    + out("12-file-info.json", "JSON с информацией о файле")
    + p("Информация о папке:")
    + code("curl -s -u admin:<пароль> http://localhost:8081/artifactory/api/storage/myapp-local/myapp/")
    + out("12-folder-info.json", "Дочерние элементы myapp")
    + p("В ответе есть size, createdBy, created, checksums, downloadUri. В children версии 1.0.0 и 1.0.1.")
)))

sections_dz1.append(("t13", "Задание 13. Конвейер: извлекаем только SHA-256", (
    p("Вписал пароль и <code>sha256</code> в <code>info.sh</code>:")
    + fileblock("task13-pipe/info.sh", "info.sh")
    + p("Запуск:")
    + code("./info.sh")
    + out("13-info.txt", "Вывод скрипта")
    + p("<code>grep</code> оставляет поле sha256, <code>sort -u</code> убирает дубль.")
)))

sections_dz1.append(("t14", "Задание 14. Честная загрузка с проверкой суммы", (
    p("Загрузил с правильной суммой:")
    + fileblock("task14-checksum/checked-upload.sh", "checked-upload.sh")
    + out("14-good.txt", "Ответ: HTTP 201")
    + p("Проверил с суммой <code>0000</code>:")
    + out("14-bad.txt", "Ответ: HTTP 409")
    + p("Файл на сервере остался с правильной суммой:")
    + out("14-server-sha.txt", "SHA-256 файла в репозитории")
    + note("Правильная сумма даёт 201, неправильная 409. Файл с ошибкой не принят.")
)))

sections_dz1.append(("t15", "Задание 15. Поиск по хранилищу (AQL)", (
    p("Первый запрос ищет все <code>myapp*</code>:")
    + code("""curl -s -u admin:<пароль> -X POST -H "Content-Type: text/plain" \\
  -d 'items.find({"repo": "myapp-local", "name": {"$match": "myapp*"}})' \\
  http://localhost:8081/artifactory/api/search/aql""")
    + out("15-aql1.json", "Результат первого запроса")
    + p("Второй запрос ищет путь <code>myapp/1.0.0*</code>:")
    + code("""curl -s -u admin:<пароль> -X POST -H "Content-Type: text/plain" \\
  -d 'items.find({"repo": "myapp-local", "path": {"$match": "myapp/1.0.0*"}})' \\
  http://localhost:8081/artifactory/api/search/aql""")
    + out("15-aql2.json", "Результат второго запроса")
    + note("Итоговый запрос: <code>items.find({\"repo\": \"myapp-local\", \"path\": {\"$match\": \"myapp/1.0.0*\"}})</code>. Он вернул один файл.")
)))

sections_dz2: list[tuple[str, str, str]] = []

sections_dz2.append(("p01", "Pro 1. Retention: чистка старых версий", (
    p("Опубликовал 1.0.2, 1.0.3 и 1.0.4. В <code>cleanup.sh</code> вписал пароль и <code>DELETE</code>:")
    + fileblock("pro01-cleanup/cleanup.sh", "cleanup.sh")
    + p("Запуск:")
    + out("pro01-cleanup-output.txt", "Вывод cleanup.sh")
    + p("Проверка:")
    + code("curl -s -u admin:<пароль> http://localhost:8081/artifactory/api/storage/myapp-local/myapp/ | grep uri")
    + out("pro01-list-after.txt", "Версии после очистки")
    + p("Остались 1.0.3 и 1.0.4. Каталог 1.0.1-checked тоже удалился как старая версия.")
)))

sections_dz2.append(("p02", "Pro 2. publish.sh", (
    p("Дополнил <code>publish.sh</code>: проверка версии, упаковка, загрузка, проверка 201 и SHA-256 после скачивания.")
    + fileblock("pro02-publish/publish.sh", "publish.sh")
    + p("Успешный запуск:")
    + out("pro02-publish-output.txt", "Вывод ./publish.sh 1.1.0")
    + p("Проверка с неверным паролем:")
    + out("pro02-wrong-password.txt", "Вывод и код возврата")
    + p("С неверным паролем скрипт вышел с кодом 1.")
)))

sections_dz2.append(("p03", "Pro 3. deploy.sh", (
    p("<code>deploy.sh</code> берёт последнюю версию через <code>tail -n 1</code> и распаковывает архив в <code>deploy/</code>:")
    + fileblock("pro03-deploy/deploy.sh", "deploy.sh")
    + p("Первый запуск:")
    + out("pro03-deploy-run1.txt", "Первый запуск")
    + p("Опубликовал 1.1.1 и запустил ещё раз:")
    + out("pro03-publish-1.1.1.txt", "Публикация 1.1.1")
    + out("pro03-deploy-run2.txt", "Второй запуск")
    + p("Второй запуск развернул 1.1.1.")
)))

sections_dz2.append(("p04", "Pro 4. Права доступа", (
    p("Создал пользователя <code>developer</code> и разрешение <code>myapp-dev</code> на <code>myapp-local</code>. Дал Read и Deploy/Cache, Delete не давал.")
    + img("pro04-permission.png", "Разрешение myapp-dev: Read и Deploy/Cache")
    + out("pro04-upload.txt", "Загрузка от developer: HTTP 201")
    + out("pro04-delete.txt", "Удаление от developer: HTTP 403")
    + out("pro04-admin-cleanup.txt", "Удаление тестового файла админом")
    + p("<strong>Почему CI не дают удалять?</strong> CI только публикует. Право удаления может случайно уничтожить релизы. Удалением должен заниматься отдельный retention или админ.")
)))

sections_dz2.append(("p05", "Pro 5. Секреты: пароль вне кода", (
    p("Заменил пароль в <code>publish.sh</code> на переменную окружения:")
    + code('PASSWORD="${ART_PASSWORD:?Задайте переменную ART_PASSWORD}"')
    + p("Без переменной:")
    + out("pro05-no-env.txt", "Запуск без ART_PASSWORD")
    + p("С переменной:")
    + code("export ART_PASSWORD='ArtifactoryLab2026!'\n./publish.sh 1.2.0")
    + out("pro05-with-env.txt", "Запуск с ART_PASSWORD")
    + p("Настроил <code>~/.netrc</code> и <code>_netrc</code>, <code>curl -n</code> работает:")
    + out("pro05-curl-n.txt", "Вывод curl -n")
    + p("<strong>Какой способ для CI?</strong> Секреты CI (переменные или OIDC), не <code>.netrc</code>. Секрет не в коде и не на диске агента, его можно ротировать, он маскируется в логах. <code>.netrc</code> удобен локально.")
)))

sections_dz2.append(("p06", "Pro 6. Remote-репозиторий и кэш", (
    p("Создал remote Maven <code>maven-central</code> с URL <code>https://repo1.maven.org/maven2</code>.")
    + p("Первый запрос junit скачался из Maven Central, второй из кэша:")
    + code("curl -s -u admin:<пароль> -o /dev/null -w \"HTTP %{http_code}, time %{time_total}s, size %{size_download}\\n\" \\\n  http://localhost:8081/artifactory/maven-central/junit/junit/4.13.2/junit-4.13.2.jar")
    + out("pro06-timing.txt", "Время первого и второго скачивания")
    + img("pro06-cache.png", "Кэш junit в maven-central")
    + p("<strong>Чем remote отличается от local?</strong> Remote это прокси и кэш внешнего репозитория. Local хранит то, что загрузили вы или CI. Remote-кэш можно очистить, он восстановится из внешнего источника.")
)))

sections_dz2.append(("p07", "Pro 7. Virtual-репозиторий", (
    p("Создал local Maven <code>myapp-maven-local</code> и virtual Maven <code>myapp-all</code>. Включил <code>myapp-maven-local</code> и <code>maven-central</code>, local первым.")
    + p("Проверил junit через virtual:")
    + code('curl -s -u admin:<пароль> -o /dev/null -w "%{http_code}\\n" \\\n  http://localhost:8081/artifactory/myapp-all/junit/junit/4.13.2/junit-4.13.2.jar')
    + out("pro07-code.txt", "Код ответа")
    + img("pro07-virtual.png", "myapp-all: local первым, затем remote")
    + p("<strong>Если путь есть и в local, и в remote?</strong> Artifactory сначала ищет local, потом кэш, потом remote. На скриншоте local стоит первым. Если remote имеет приоритет, возможен dependency confusion: сборка получит чужой пакет с тем же именем. Защита: local первым, ограничение внешних источников, политики и проверка подписей.")
)))

sections_dz2.append(("p08", "Pro 8. Promotion: из dev в prod", (
    p("Создал <code>myapp-dev-local</code> и <code>myapp-prod-local</code>. Собрал 1.2.0, загрузил в dev, скачал и загрузил в prod без пересборки.")
    + out("pro08-dev-upload.json", "Публикация в dev")
    + out("pro08-prod-upload.json", "Публикация в prod")
    + out("pro08-sha.txt", "SHA-256 dev, prod и promo")
    + p("<strong>Что плохого в пересборке для прода?</strong> Бинарник может отличаться из-за коммита, зависимостей или окружения. В прод попадёт не то, что тестировали. Нужно промоутить тот же файл.")
)))

sections_dz2.append(("p09", "Pro 9. pipeline.sh", (
    p("Скопировал <code>myapp</code> в <code>pro02-publish</code>. <code>pipeline.sh</code> запускает publish, deploy и проверяет версию:")
    + fileblock("pro09-pipeline/pipeline.sh", "pipeline.sh")
    + p("С учётом pro05 пароль задаётся через <code>ART_PASSWORD</code>:")
    + code("export ART_PASSWORD='ArtifactoryLab2026!'\n./pipeline.sh 1.3.0")
    + out("pro09-success.txt", "Успешный запуск")
    + p("Проверка с 9.9.9:")
    + out("pro09-failure.txt", "Провал на публикации")
    + note("Пайплайн упал на публикации: <code>myapp/VERSION</code> содержит 1.3.0, запрошено 9.9.9. Код возврата 1.")
)))

sections_dz2.append(("p10", "Pro 10. GitHub Actions", (
    p("Итоговый <code>publish.yml</code>:")
    + fileblock("pro10-ci/publish.yml", "publish.yml")
    + p("Секреты <code>ART_USER</code>, <code>ART_PASSWORD</code>, <code>ART_URL</code> задаются в <strong>Settings → Secrets</strong>.")
    + p("<strong>Чем CI отличается от локального запуска?</strong> CI запускает пайплайн на чистом раннере при каждом push. Окружение одинаковое, секреты не в коде, есть логи. Локальный запуск зависит от машины, поэтому бывает «у меня работало».")
)))


def render_sections(sections: list[tuple[str, str, str]]) -> str:
    toc = "".join(
        f'<li><a href="#{sid}">{html.escape(title)}</a></li>' for sid, title, _ in sections
    )
    body = "".join(
        f'<section id="{sid}"><h2>{html.escape(title)}</h2>{content}</section>'
        for sid, title, content in sections
    )
    return f'<nav class="toc"><h2>Содержание</h2><ol>{toc}</ol></nav>{body}'


def render_document(title: str, subtitle: str, sections: list[tuple[str, str, str]]) -> str:
    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<title>{html.escape(title)}</title>
<style>
  :root {{ --accent: #1f5f8b; --border: #c9d4de; --bg: #f5f8fb; }}
  * {{ box-sizing: border-box; }}
  body {{ font-family: "Segoe UI", Arial, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #1b2530; margin: 0; padding: 26px 34px; }}
  h1 {{ font-size: 26pt; margin: 0 0 6px; color: #12314b; letter-spacing: -0.5px; }}
  .subtitle {{ font-size: 14pt; color: #36556e; margin: 0 0 22px; }}
  h2 {{ font-size: 15pt; color: #12314b; border-bottom: 2px solid var(--accent); padding-bottom: 5px; margin: 28px 0 12px; }}
  p {{ margin: 8px 0; }}
  a {{ color: #0b63a8; text-decoration: none; }}
  .meta {{ background: var(--bg); border: 1px solid var(--border); border-radius: 8px; padding: 14px 18px; margin: 18px 0; }}
  .meta p {{ margin: 4px 0; }}
  .note {{ background: #eef7ee; border-left: 4px solid #4b8f4b; padding: 10px 14px; margin: 12px 0; }}
  .out {{ margin: 10px 0 16px; }}
  .caption {{ font-size: 9pt; color: #536774; margin-bottom: 4px; }}
  pre.code {{ background: #f3f6f9; border: 1px solid #d9e2ea; border-radius: 6px; padding: 10px 12px; margin: 6px 0 14px; white-space: pre-wrap; word-break: break-word; font-family: Consolas, "Courier New", monospace; font-size: 8.4pt; line-height: 1.35; }}
  figure {{ margin: 12px 0 18px; page-break-inside: avoid; }}
  img {{ max-width: 100%; border: 1px solid #c8d2db; border-radius: 3px; }}
  figcaption {{ font-size: 9pt; color: #536774; margin-top: 5px; }}
  .toc {{ background: #f7fafc; border: 1px solid var(--border); border-radius: 8px; padding: 12px 22px 10px; margin: 22px 0 28px; page-break-before: always; page-break-after: always; }}
  .toc h2 {{ border: 0; margin: 0 0 8px; padding: 0; font-size: 14pt; }}
  .toc ol {{ margin: 0; padding-left: 22px; columns: 2; }}
  .toc li {{ margin: 2px 0; }}
  section > h2 {{ page-break-before: always; }}
  .title-page {{ min-height: 720px; display: flex; flex-direction: column; justify-content: center; }}
  .title-page .label {{ color: #5b7386; font-size: 12pt; margin-bottom: 6px; }}
  .title-page .small {{ color: #536774; font-size: 10pt; margin-top: 18px; }}
</style>
</head>
<body>
<div class="title-page">
  <div class="label">Лабораторная работа: JFrog Artifactory</div>
  <h1>{html.escape(title)}</h1>
  <div class="subtitle">{html.escape(subtitle)}</div>
  <div class="meta">
    <p><strong>Выполнил:</strong> Adnilebig-cook</p>
    <p><strong>Репозиторий:</strong> <a href="{REPO}">{REPO}</a></p>
    <p><strong>Стенд:</strong> Docker Desktop 20.10.17 / Docker Compose v2.10.2; Artifactory OSS 7.161.26; PostgreSQL 16.</p>
    <p><strong>Пароль стенда:</strong> <code>{PASSWORD}</code>.</p>
  </div>
  <div class="small">Команды и выводы получены на локальном стенде. Сырые выводы и скриншоты лежат в <code>reports/</code>.</div>
</div>
{render_sections(sections)}
</body>
</html>"""


def write_html(name: str, content: str) -> None:
    (REPORTS / name).write_text(content, encoding="utf-8")


write_html(
    "ДЗ1_отчет.html",
    render_document("Домашняя работа №1", "Базовый уровень: task01-task15", sections_dz1),
)
write_html(
    "ДЗ2_отчет.html",
    render_document("Домашняя работа №2", "Повышенный уровень: pro01-pro10", sections_dz2),
)
write_html(
    "ОТЧЕТ_ДЗ1_ДЗ2.html",
    render_document("Домашние работы №1 и №2", "Базовый и повышенный уровень: task01-task15, pro01-pro10", sections_dz1 + sections_dz2),
)

links = f"""Ссылка на открытый репозиторий с выполненными заданиями:
{REPO}

Отчёты в репозитории:
{REPO}/blob/main/reports/ДЗ1_отчет.pdf  (task01-task15)
{REPO}/blob/main/reports/ДЗ2_отчет.pdf  (pro01-pro10)
{REPO}/blob/main/reports/ОТЧЕТ_ДЗ1_ДЗ2.pdf  (оба задания вместе)

Короткая ссылка на репозиторий: {REPO}
"""
(REPORTS / "ДЗ1_ссылка.txt").write_text(
    f"ДЗ1 (task01-task15)\n\n{links}", encoding="utf-8"
)
(REPORTS / "ДЗ2_ссылка.txt").write_text(
    f"ДЗ2 (pro01-pro10)\n\n{links}", encoding="utf-8"
)
(REPORTS / "ОТЧЕТ_ссылки.txt").write_text(links, encoding="utf-8")

print("Generated HTML reports and link files in", REPORTS)
