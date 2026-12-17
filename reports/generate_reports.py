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


def code(text: str, cls: str = "") -> str:
    return f'<pre class="code {cls}">{html.escape(text)}</pre>'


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


# ---------------------------------------------------------------------------
# ДЗ1
# ---------------------------------------------------------------------------

sections_dz1: list[tuple[str, str, str]] = []

sections_dz1.append(("t01", "Задание 1. Запуск стенда", (
    p("В корне репозитория поднят стенд из <code>docker-compose.yml</code> (Artifactory OSS + PostgreSQL 16):")
    + code("docker compose up -d")
    + p("Проверка состояния контейнеров:")
    + code("docker compose ps")
    + out("01-docker-compose-ps.txt", "Вывод <code>docker compose ps</code>")
    + p("Оба контейнера — <code>artifactory</code> и <code>artifactory-postgres</code> — находятся в статусе <code>healthy</code>.")
)))

sections_dz1.append(("t02", "Задание 2. Проверка готовности сервиса", (
    p("Health-endpoint роутера Artifactory возвращает <code>200</code> и JSON со статусами сервисов:")
    + code("curl -i http://localhost:8082/router/api/v1/system/health")
    + out("02-health.txt", "Ответ health-endpoint")
    + p("Веб-интерфейс также отвечает кодом <code>200</code>:")
    + code('curl -o /dev/null -w "%{http_code}\\n" http://localhost:8082/ui/')
    + out("02-ui-code.txt", "HTTP-код UI")
    + p("Версия установленного Artifactory: OSS <code>7.161.26</code> (полный ответ API сохранён в <code>reports/raw/02-system-version.json</code>).")
)))

sections_dz1.append(("t03", "Задание 3. Вход в интерфейс и смена пароля", (
    p("Веб-интерфейс открыт по адресу <code>http://localhost:8082</code>, выполнен вход под <code>admin</code>. "
      "Мастер первичной настройки (onboarding) предложил сменить пароль; новый пароль администратора — "
      "<code>ArtifactoryLab2026!</code> (пароль локального учебного стенда). Затем шаги настройки Base URL, прокси "
      "и репозиториев были пропущены.")
    + p("После завершения onboarding открывается главный экран приложения:")
    + img("task03-main.png", "Главный экран Artifactory после входа")
    + p("Проверка нового пароля через REST API:")
    + code("curl -u admin:<пароль> http://localhost:8081/artifactory/api/repositories")
    + p("API возвращает список репозиториев (код 200), а старый пароль <code>password</code> даёт 401 — пароль действительно изменён.")
)))

sections_dz1.append(("t04", "Задание 4. Создание репозитория в интерфейсе", (
    p("В <strong>Administration → Repositories → Create a Repository → Local</strong> выбран пакетный тип "
      "<strong>Generic</strong> и создан репозиторий с ключом <code>myapp-local</code>.")
    + p("В списке всех репозиториев видны как демонстрационный <code>example-repo-local</code>, так и созданный <code>myapp-local</code>:")
    + img("task04-repositories.png", "Список репозиториев: example-repo-local и myapp-local")
)))

sections_dz1.append(("t05", "Задание 5. Список репозиториев через API", (
    p("Запрос к REST API:")
    + code("curl -u admin:<пароль> http://localhost:8081/artifactory/api/repositories")
    + out("05-repositories-api.json", "JSON-список репозиториев")
    + p("В ответе присутствует блок <code>myapp-local</code> с типом <code>LOCAL</code> и пакетным типом <code>Generic</code>.")
    + p("Дополнительно проверено, что в Artifactory OSS создание репозитория через REST API недоступно — возвращается сообщение о лицензии Pro:")
    + out("05-create-api-test.txt", "Ответ на попытку создать репозиторий через API")
)))

sections_dz1.append(("t06", "Задание 6. Сборка приложения и архива", (
    p("В <code>task06-build-app/myapp</code> созданы <code>main.py</code> и <code>VERSION</code> с версией <code>1.0.0</code>; "
      "затем каталог упакован:")
    + code("tar -czf myapp-1.0.0.tar.gz -C myapp .")
    + p("Проверка содержимого архива:")
    + code("tar -tzf myapp-1.0.0.tar.gz")
    + out("06-tar-list.txt", "Размер архива и его содержимое")
    + p("Внутри архива — <code>./main.py</code> и <code>./VERSION</code>.")
)))

sections_dz1.append(("t07", "Задание 7. Публикация артефакта", (
    p("В <code>task07-upload/upload.sh</code> подставлен пароль администратора. Архив скопирован из задания 6 и опубликован:")
    + fileblock("task07-upload/upload.sh", "upload.sh")
    + code("./upload.sh")
    + out("07-upload.json", "Ответ Artifactory на загрузку (JSON)")
    + p("Artifactory сам посчитал контрольные суммы. SHA-256 загруженного архива — "
      "<code>807496cd168bcc06af82e9eea8270d052d10ac547f08ec68245b898b53c19dac</code>.")
)))

sections_dz1.append(("t08", "Задание 8. Артефакт в веб-интерфейсе", (
    p("Артефакт найден в дереве <strong>Artifactory → Artifacts → myapp-local → myapp → 1.0.0 → myapp-1.0.0.tar.gz</strong>. "
      "На вкладке <strong>General</strong> отображаются размер, автор загрузки и контрольные суммы. "
      "SHA-256 в интерфейсе совпадает с суммой из ответа при загрузке.")
    + img("task08-artifact.png", "Панель файла с контрольными суммами (скриншот сделан до retention-очистки из pro01)")
    + p("Скриншот сделан сразу после публикации 1.0.0; позже версия 1.0.0 была удалена скриптом retention из pro01, "
      "но на момент выполнения задания артефакт существовал.")
)))

sections_dz1.append(("t09", "Задание 9. Скачивание артефакта", (
    p("Артефакт скачан обратно из репозитория:")
    + code("curl -u admin:<пароль> -O http://localhost:8081/artifactory/myapp-local/myapp/1.0.0/myapp-1.0.0.tar.gz")
    + out("09-ls.txt", "Скачанный файл")
    + p("Файл <code>myapp-1.0.0.tar.gz</code> появился в каталоге <code>task09-download</code>.")
)))

sections_dz1.append(("t10", "Задание 10. Проверка целостности (SHA-256)", (
    p("Сумма скачанного файла вычислена локально и сравнена с суммой, которую хранит Artifactory:")
    + code("shasum -a 256 myapp-1.0.0.tar.gz")
    + out("10-sha256.txt", "Локальная сумма и сумма из API")
    + p("Обе суммы совпали: <code>807496cd168bcc06af82e9eea8270d052d10ac547f08ec68245b898b53c19dac</code>.")
    + p("Дополнительно выполнен эксперимент из шага 3: в скачанный файл добавлены посторонние байты, сумма изменилась; "
      "после удаления файла и повторного скачивания исходная сумма восстановилась. Для этого версия 1.0.0 была временно "
      "возвращена в репозиторий (к тому моменту её уже удалила retention-очистка pro01), а затем снова удалена.")
    + out("10-experiment.txt", "Эксперимент с подменой файла и повторным скачиванием")
)))

sections_dz1.append(("t11", "Задание 11. Выпуск новой версии 1.0.1", (
    p("Приложение изменено (<code>main.py</code> и <code>VERSION</code>), собран архив <code>myapp-1.0.1.tar.gz</code> и опубликован рядом с 1.0.0:")
    + code("curl -u admin:<пароль> -T myapp-1.0.1.tar.gz http://localhost:8081/artifactory/myapp-local/myapp/1.0.1/myapp-1.0.1.tar.gz")
    + out("11-upload-1.0.1.json", "Ответ на публикацию версии 1.0.1")
    + p("В дереве репозитория теперь две версии:")
    + img("task11-two-versions.png", "Версии 1.0.0 и 1.0.1 в дереве Artifactory")
    + p("SHA-256 версий различается: <code>807496cd…</code> у 1.0.0 и <code>859b068e…</code> у 1.0.1 — содержимое архивов разное, история версий сохранена.")
)))

sections_dz1.append(("t12", "Задание 12. Паспорт артефакта", (
    p("Информация о файле через API:")
    + code("curl -s -u admin:<пароль> http://localhost:8081/artifactory/api/storage/myapp-local/myapp/1.0.0/myapp-1.0.0.tar.gz")
    + out("12-file-info.json", "JSON с информацией о файле")
    + p("Информация о папке с версиями:")
    + code("curl -s -u admin:<пароль> http://localhost:8081/artifactory/api/storage/myapp-local/myapp/")
    + out("12-folder-info.json", "Дочерние элементы каталога myapp")
    + p("В ответе присутствуют <code>size</code>, <code>createdBy</code>, <code>created</code>, <code>checksums</code> и <code>downloadUri</code>; "
      "в списке <code>children</code> — версии <code>1.0.0</code> и <code>1.0.1</code>.")
)))

sections_dz1.append(("t13", "Задание 13. Конвейер: извлекаем только SHA-256", (
    p("В <code>task13-pipe/info.sh</code> подставлен пароль и поле <code>sha256</code>. Итоговый скрипт:")
    + fileblock("task13-pipe/info.sh", "info.sh")
    + p("Запуск:")
    + code("./info.sh")
    + out("13-info.txt", "Вывод конвейера — только значение SHA-256")
    + p("Команда <code>grep \"sha256\" | cut -d'\"' -f4 | sort -u</code> оставляет значение суммы и убирает дубликат из <code>originalChecksums</code>.")
)))

sections_dz1.append(("t14", "Задание 14. Честная загрузка с проверкой суммы", (
    p("В <code>checked-upload.sh</code> подставлены пароль и корректная сумма архива 1.0.1. Загрузка с верной суммой:")
    + fileblock("task14-checksum/checked-upload.sh", "checked-upload.sh (корректная сумма)")
    + out("14-good.txt", "Загрузка с верной суммой — HTTP 201")
    + p("Для проверки отказа был сделан временный экземпляр скрипта с <code>SUM=\"0000\"</code>:")
    + out("14-bad.txt", "Загрузка с неверной суммой — HTTP 409")
    + p("Файл, ранее принятый с корректной суммой, остался в хранилище. Его SHA-256 на сервере:")
    + out("14-server-sha.txt", "Сумма файла в репозитории после отклонённой загрузки")
    + note("Верная сумма → <strong>201</strong>, неверная → <strong>409</strong>; файл с неверной суммой в хранилище не попал.")
)))

sections_dz1.append(("t15", "Задание 15. Поиск по хранилищу (AQL)", (
    p("Первый запрос — все файлы <code>myapp*</code> в репозитории <code>myapp-local</code>:")
    + code("""curl -s -u admin:<пароль> -X POST -H "Content-Type: text/plain" \\
  -d 'items.find({"repo": "myapp-local", "name": {"$match": "myapp*"}})' \\
  http://localhost:8081/artifactory/api/search/aql""")
    + out("15-aql1.json", "Результат первого AQL-запроса")
    + p("Второй запрос — только версия 1.0.0 по пути:")
    + code("""curl -s -u admin:<пароль> -X POST -H "Content-Type: text/plain" \\
  -d 'items.find({"repo": "myapp-local", "path": {"$match": "myapp/1.0.0*"}})' \\
  http://localhost:8081/artifactory/api/search/aql""")
    + out("15-aql2.json", "Результат второго AQL-запроса")
    + note("Итоговый AQL-запрос: <code>items.find({\"repo\": \"myapp-local\", \"path\": {\"$match\": \"myapp/1.0.0*\"}})</code>. "
           "Он возвращает ровно один файл — <code>myapp/1.0.0/myapp-1.0.0.tar.gz</code>.")
)))

# ---------------------------------------------------------------------------
# ДЗ2
# ---------------------------------------------------------------------------

sections_dz2: list[tuple[str, str, str]] = []

sections_dz2.append(("p01", "Pro 1. Retention: чистка старых версий", (
    p("Сначала опубликованы версии 1.0.2, 1.0.3 и 1.0.4 (скрипт публикации повторён с разными версиями). "
      "В <code>cleanup.sh</code> подставлены пароль и HTTP-метод удаления <code>DELETE</code>:")
    + fileblock("pro01-cleanup/cleanup.sh", "cleanup.sh")
    + p("Запуск и результат:")
    + out("pro01-cleanup-output.txt", "Вывод cleanup.sh")
    + p("Проверочная команда:")
    + code("curl -s -u admin:<пароль> http://localhost:8081/artifactory/api/storage/myapp-local/myapp/ | grep uri")
    + out("pro01-list-after.txt", "Версии после очистки")
    + p("Остались только <code>1.0.3</code> и <code>1.0.4</code>. В расчёт также попал каталог <code>1.0.1-checked</code> из задания 14 — он также был удалён как старая версия.")
)))

sections_dz2.append(("p02", "Pro 2. publish.sh — скрипт публикации", (
    p("Скрипт дополнен: проверка соответствия <code>myapp/VERSION</code> запрошенной версии, упаковка каталога <code>myapp</code>, "
      "загрузка, проверка кода <code>201</code> и бонусная проверка SHA-256 после обратного скачивания.")
    + fileblock("pro02-publish/publish.sh", "publish.sh (итоговая версия; пароль берётся из ART_PASSWORD после pro05)")
    + p("Успешный запуск:")
    + out("pro02-publish-output.txt", "Вывод ./publish.sh 1.1.0")
    + p("Проверка обработки ошибки — временная копия скрипта с неверным паролем:")
    + out("pro02-wrong-password.txt", "Вывод при неверном пароле и код возврата")
    + note("При ошибке загрузки скрипт завершается с кодом возврата <strong>1</strong>; успешная публикация печатает «Опубликовано».")
)))

sections_dz2.append(("p03", "Pro 3. deploy.sh — скрипт деплоя", (
    p("Скрипт находит последнюю версию (<code>tail -n 1</code> отсортированного списка), скачивает её и распаковывает в каталог <code>deploy</code> "
      "командой <code>tar -xzf</code>:")
    + fileblock("pro03-deploy/deploy.sh", "deploy.sh")
    + p("Первый запуск (последняя версия на тот момент — 1.1.0):")
    + out("pro03-deploy-run1.txt", "Первый запуск deploy.sh")
    + p("Затем через pro02 опубликована версия 1.1.1 и деплой выполнен ещё раз:")
    + out("pro03-publish-1.1.1.txt", "Публикация 1.1.1")
    + out("pro03-deploy-run2.txt", "Второй запуск deploy.sh")
    + p("Скрипт развернул именно новую последнюю версию 1.1.1.")
)))

sections_dz2.append(("p04", "Pro 4. Права доступа", (
    p("В <strong>User Management → Users → New user</strong> создан пользователь <code>developer</code> "
      "с паролем <code>DeveloperLab2026!</code> и группой <code>readers</code>. В <strong>Permissions</strong> создано разрешение "
      "<code>myapp-dev</code>: репозиторий <code>myapp-local</code>, пользователь <code>developer</code>, права "
      "<strong>Read</strong> и <strong>Deploy/Cache</strong>; право <strong>Delete/Overwrite</strong> не выдано.")
    + img("pro04-permission.png", "Настройка разрешения myapp-dev: Read и Deploy/Cache, без Delete/Overwrite")
    + p("Проверка загрузки под пользователем developer:")
    + out("pro04-upload.txt", "Загрузка test.txt пользователем developer — HTTP 201")
    + p("Проверка удаления под пользователем developer:")
    + out("pro04-delete.txt", "Удаление пользователем developer — HTTP 403")
    + p("Уборка под администратором:")
    + out("pro04-admin-cleanup.txt", "Удаление тестового файла администратором")
    + p("<strong>Почему CI-пользователю не дают право удалять?</strong> Принцип наименьших привилегий: CI-пайплайн должен только "
      "публиковать артефакты. Право удаления позволяет случайно или намеренно уничтожить релизы и историю версий. "
      "Удаление должно быть отдельной контролируемой операцией (retention-процесс или администратор), чтобы компрометация "
      "CI-учётной записи не привела к потере артефактов.")
)))

sections_dz2.append(("p05", "Pro 5. Секреты: пароль вне кода", (
    p("В <code>publish.sh</code> строка с паролем заменена на переменную окружения:")
    + code('PASSWORD="${ART_PASSWORD:?Задайте переменную ART_PASSWORD}"')
    + p("Запуск без переменной окружения — скрипт обязан остановиться:")
    + out("pro05-no-env.txt", "Запуск без ART_PASSWORD")
    + p("Запуск с переменной окружения:")
    + code("export ART_PASSWORD='ArtifactoryLab2026!'\n./publish.sh 1.2.0")
    + out("pro05-with-env.txt", "Запуск с ART_PASSWORD")
    + p("Способ 2 — файл <code>~/.netrc</code> (создан также <code>_netrc</code> для Windows-сборки curl; права <code>chmod 600</code>):")
    + code("machine localhost\nlogin admin\npassword <пароль>\n\ncurl -n http://localhost:8081/artifactory/api/repositories")
    + out("pro05-curl-n.txt", "Вывод curl -n (аутентификация из netrc)")
    + p("<strong>Какой способ выбрать для CI?</strong> Для CI лучше переменные окружения/секреты CI-системы (или OIDC-токены), "
      "а не <code>.netrc</code>: секрет не попадает в репозиторий и не хранится файлом на диске агента, CI-система маскирует "
      "его в логах, выдаёт секреты только нужному job и позволяет ротировать/ограничивать доступ. <code>.netrc</code> удобен "
      "для локальной разработки, но на общем CI-агенте файл с паролем — дополнительный риск утечки.")
)))

sections_dz2.append(("p06", "Pro 6. Remote-репозиторий и кэш", (
    p("В интерфейсе создан remote-репозиторий <code>maven-central</code> типа Maven с URL <code>https://repo1.maven.org/maven2</code>.")
    + p("Первый запрос junit проходит во внешний Maven Central, второй — из локального кэша Artifactory:")
    + code("curl -s -u admin:<пароль> -o /dev/null -w \"HTTP %{http_code}, time %{time_total}s, size %{size_download}\\n\" \\\n  http://localhost:8081/artifactory/maven-central/junit/junit/4.13.2/junit-4.13.2.jar")
    + out("pro06-timing.txt", "Время первого и второго скачивания")
    + img("pro06-cache.png", "Кэшированный junit в дереве maven-central")
    + p("<strong>Чем remote-репозиторий отличается от local?</strong> Local хранит артефакты, которые в него загрузили вы или ваш CI; "
      "это источник истины для собственных сборок. Remote является прокси-кэшем внешнего репозитория: при первом запросе "
      "Artifactory скачивает артефакт из внешнего источника и сохраняет в кэше, а последующие запросы отдаёт локально. "
      "Содержимое remote-кэша можно потерять/очистить — оно всегда может быть повторно получено из внешнего источника.")
)))

sections_dz2.append(("p07", "Pro 7. Virtual-репозиторий", (
    p("Для объединения local и remote создан virtual-репозиторий <code>myapp-all</code> типа Maven. "
      "Так как существующие локальные репозитории (<code>example-repo-local</code>, <code>myapp-local</code>) имеют тип Generic, "
      "для virtual был создан локальный Maven-репозиторий <code>myapp-maven-local</code>; в <code>myapp-all</code> включены "
      "<code>myapp-maven-local</code> и <code>maven-central</code>.")
    + p("Проверка выдачи внешнего пакета через virtual:")
    + code('curl -s -u admin:<пароль> -o /dev/null -w "%{http_code}\\n" \\\n  http://localhost:8081/artifactory/myapp-all/junit/junit/4.13.2/junit-4.13.2.jar')
    + out("pro07-code.txt", "Код ответа через virtual-репозиторий")
    + img("pro07-virtual.png", "Настройка virtual-репозитория myapp-all: локальный репозиторий первым, затем remote")
    + p("<strong>Что будет, если один и тот же путь есть и в local, и в remote?</strong> Virtual-репозиторий отдаст "
      "артефакт из того репозитория, который имеет приоритет. В этой версии Artifactory интерфейс прямо указывает, что "
      "сначала всегда ищутся local-репозитории, затем кэш и только потом remote. Поэтому локальная внутренняя версия "
      "должна иметь приоритет над внешней. Если же порядок настроен иначе (или в другом менеджере пакетов remote имеет "
      "приоритет), злоумышленник может опубликовать во внешнем репозитории пакет с тем же именем/версией, что и внутренний "
      "<em>dependency confusion</em>; сборка получит чужой код. Для защиты нужно держать внутренний репозиторий первым, "
      "ограничивать внешние источники/имена пакетов, использовать политики и проверку подписей/контрольных сумм.")
)))

sections_dz2.append(("p08", "Pro 8. Promotion: из dev в prod", (
    p("Созданы два Generic-репозитория: <code>myapp-dev-local</code> и <code>myapp-prod-local</code>. "
      "Версия 1.2.0 собрана в задании 6 и опубликована в dev, затем скачана без пересборки и загружена в prod:")
    + out("pro08-dev-upload.json", "Публикация 1.2.0 в myapp-dev-local")
    + out("pro08-prod-upload.json", "Публикация того же бинарника в myapp-prod-local")
    + p("Сравнение SHA-256:")
    + out("pro08-sha.txt", "Суммы dev, prod и скачанного promo.tar.gz")
    + p("<strong>Что плохого в схеме «для прода пересоберём заново»?</strong> Пересборка не гарантирует тот же бинарник: "
      "могут измениться коммит, зависимости, версия компилятора/рантайма, артефакты сборки или закэшированные пакеты. "
      "В прод попадёт код, который не проходил тестирование. Кроме того, нарушается прослеживаемость: по хешу нельзя "
      "доказать, что в проде именно протестированный артефакт. Правило — промоутить биты, а не исходники.")
)))

sections_dz2.append(("p09", "Pro 9. pipeline.sh — мини-CI/CD", (
    p("Каталог <code>myapp</code> скопирован в <code>pro02-publish</code>. Пайплайн запускает публикацию, деплой и проверяет, "
      "что развёрнута запрошенная версия:")
    + fileblock("pro09-pipeline/pipeline.sh", "pipeline.sh")
    + p("С учётом pro05 переменная <code>ART_PASSWORD</code> задаётся в окружении:")
    + code("export ART_PASSWORD='ArtifactoryLab2026!'\n./pipeline.sh 1.3.0")
    + out("pro09-success.txt", "Успешный прогон pipeline.sh 1.3.0")
    + p("Проверка на ошибку — версия 9.9.9 отсутствует в <code>myapp/VERSION</code>:")
    + out("pro09-failure.txt", "Провал pipeline.sh 9.9.9")
    + note("Пайплайн падает на этапе публикации с понятным сообщением и кодом возврата 1, потому что <code>set -euo pipefail</code> "
           "останавливает выполнение при первой ошибке. Публикация и деплой запускаются в подкаталогах своих скриптов, "
           "чтобы относительные пути <code>myapp</code> и <code>deploy</code> были корректны.")
)))

sections_dz2.append(("p10", "Pro 10. GitHub Actions", (
    p("Далее приведён итоговый <code>publish.yml</code>:")
    + fileblock("pro10-ci/publish.yml", "publish.yml")
    + p("YAML успешно разбирается парсером; workflow рассчитан на секреты <code>ART_USER</code>, <code>ART_PASSWORD</code>, "
      "<code>ART_URL</code>, задаваемые в <strong>Settings → Secrets</strong> репозитория.")
    + p("<strong>Чем запуск в CI отличается от локального publish.sh?</strong> CI запускает пайплайн на чистом "
      "эфемерном раннере при каждом push: окружение воспроизводимо и одинаково для всех, секреты подставляются из "
      "защищённого хранилища и не лежат в коде, выполняются ровно закоммиченные шаги, есть логи и история запусков. "
      "Локальный запуск зависит от машины разработчика, установленных версий, локальных файлов и переменных — "
      "отсюда «у меня работало». CI также позволяет блокировать merge при провале пайплайна и централизованно ротировать доступы.")
)))

# ---------------------------------------------------------------------------
# HTML/PDF
# ---------------------------------------------------------------------------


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
  h3 {{ font-size: 12pt; color: #1b3d56; margin: 16px 0 6px; }}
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
  section {{ page-break-inside: auto; }}
  section > h2 {{ page-break-before: always; }}
  .title-page {{ min-height: 720px; display: flex; flex-direction: column; justify-content: center; }}
  .title-page .label {{ color: #5b7386; font-size: 12pt; margin-bottom: 6px; }}
  .title-page .repo {{ margin-top: 26px; font-size: 11pt; word-break: break-all; }}
  .title-page .small {{ color: #536774; font-size: 10pt; margin-top: 18px; }}
  .pill {{ display: inline-block; background: #e8f1f8; color: #12314b; border-radius: 999px; padding: 2px 10px; font-size: 9pt; margin-right: 6px; }}
</style>
</head>
<body>
<div class="title-page">
  <div class="label">Лабораторная работа: JFrog Artifactory</div>
  <h1>{html.escape(title)}</h1>
  <div class="subtitle">{html.escape(subtitle)}</div>
  <div class="meta">
    <p><strong>Выполнил:</strong> Adnilebig-cook</p>
    <p><strong>Репозиторий с решениями и отчётами:</strong> <a href="{REPO}">{REPO}</a></p>
    <p><strong>Стенд:</strong> Docker Desktop 20.10.17 / Docker Compose v2.10.2; Artifactory OSS 7.161.26; PostgreSQL 16.</p>
    <p><strong>Пароль администратора локального стенда:</strong> <code>{PASSWORD}</code>.</p>
    <p><strong>Рабочие материалы и Docker-данные:</strong> перенесены на диск <code>D:</code>; пути старых каталогов на <code>C:</code> оставлены junction-ссылками для совместимости.</p>
  </div>
  <div class="repo"><strong>Ссылка для проверки:</strong> <a href="{REPO}">{REPO}</a></div>
  <div class="small">В отчёте приведены команды, выводы и скриншоты, полученные на локальном стенде. Все файлы отчёта и сырые выводы лежат в каталоге <code>reports/</code> репозитория.</div>
</div>
{render_sections(sections)}
</body>
</html>"""


def write_html(name: str, content: str) -> None:
    (REPORTS / name).write_text(content, encoding="utf-8")


write_html(
    "ДЗ1_отчет.html",
    render_document("Домашняя работа №1", "Базовый уровень: task01–task15", sections_dz1),
)
write_html(
    "ДЗ2_отчет.html",
    render_document("Домашняя работа №2", "Повышенный уровень: pro01–pro10", sections_dz2),
)
write_html(
    "ОТЧЕТ_ДЗ1_ДЗ2.html",
    render_document("Домашние работы №1 и №2", "Базовый и повышенный уровень: task01–task15, pro01–pro10", sections_dz1 + sections_dz2),
)

links = f"""Ссылка на открытый репозиторий с выполненными заданиями:
{REPO}

Отчёты в репозитории:
{REPO}/blob/main/reports/ДЗ1_отчет.pdf  (task01–task15)
{REPO}/blob/main/reports/ДЗ2_отчет.pdf  (pro01–pro10)
{REPO}/blob/main/reports/ОТЧЕТ_ДЗ1_ДЗ2.pdf  (оба задания вместе)

Короткая ссылка на репозиторий: {REPO}
"""
(REPORTS / "ДЗ1_ссылка.txt").write_text(
    f"ДЗ1 (task01–task15)\n\n{links}", encoding="utf-8"
)
(REPORTS / "ДЗ2_ссылка.txt").write_text(
    f"ДЗ2 (pro01–pro10)\n\n{links}", encoding="utf-8"
)
(REPORTS / "ОТЧЕТ_ссылки.txt").write_text(links, encoding="utf-8")

print("Generated HTML reports and link files in", REPORTS)
