# Выполненные задания лабораторной работы JFrog Artifactory

**Ссылка на репозиторий:** https://github.com/Adnilebig-cook/artifactory-lab-solutions

## Отчёты

- [ДЗ1 — базовый уровень, task01–task15](reports/ДЗ1_отчет.pdf)
- [ДЗ2 — повышенный уровень, pro01–pro10](reports/ДЗ2_отчет.pdf)
- [Общий отчёт по обоим заданиям](reports/ОТЧЕТ_ДЗ1_ДЗ2.pdf)
- Ссылки для ЛМС: [ДЗ1](reports/ДЗ1_ссылка.txt), [ДЗ2](reports/ДЗ2_ссылка.txt), [общий файл](reports/ОТЧЕТ_ссылки.txt)

В отчётах приведены команды, выводы и скриншоты, а сырые выводы лежат в `reports/raw/`, скриншоты — в `reports/img/`.

## Что сделано

- Поднят стенд Artifactory OSS 7.161.26 + PostgreSQL 16 через `docker compose`.
- Сменён пароль администратора, создан Generic-репозиторий `myapp-local`.
- Собраны и опубликованы версии приложения, проверены скачивание, SHA-256, паспорт артефакта, AQL, загрузка с проверкой суммы.
- Заполнены скрипты `task07-upload/upload.sh`, `task13-pipe/info.sh`, `task14-checksum/checked-upload.sh`.
- Выполнены pro-задания: retention, publish/deploy, права, секреты, remote/virtual, promotion, mini-CI/CD, GitHub Actions.
- В `pro02-publish/publish.sh` пароль вынесен в `ART_PASSWORD` (см. pro05); перед запуском задайте:
  ```bash
  export ART_PASSWORD='ArtifactoryLab2026!'
  ```
- `pro09-pipeline/pipeline.sh` запускает publish и deploy в подкаталогах соответствующих скриптов, чтобы относительные пути `myapp` и `deploy` были корректны.

## Примечание о среде

Рабочие материалы курса и Docker-данные перенесены на диск `D:`; старые пути на `C:` оставлены junction-ссылками для совместимости. Пароль `ArtifactoryLab2026!` — пароль локального учебного стенда.
