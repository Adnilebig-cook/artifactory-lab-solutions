# Лабораторная работа JFrog Artifactory

Репозиторий: https://github.com/Adnilebig-cook/artifactory-lab-solutions

## Отчёты

- [ДЗ1, task01-task15](reports/ДЗ1_отчет.pdf)
- [ДЗ2, pro01-pro10](reports/ДЗ2_отчет.pdf)
- [Общий отчёт](reports/ОТЧЕТ_ДЗ1_ДЗ2.pdf)

Файлы для ЛМС: [ДЗ1](reports/ДЗ1_ссылка.txt), [ДЗ2](reports/ДЗ2_ссылка.txt).

## Что сделано

- Поднят стенд Artifactory OSS 7.161.26 и PostgreSQL 16.
- Сменён пароль admin, создан Generic-репозиторий `myapp-local`.
- Собраны и опубликованы версии myapp, проверены скачивание, SHA-256, паспорт артефакта, AQL и загрузка с проверкой суммы.
- Заполнены скрипты task07, task13, task14, pro01, pro02, pro03, pro09, pro10.
- Выполнены pro01-pro10: retention, publish, deploy, права, секреты, remote, virtual, promotion, pipeline и GitHub Actions.
- В `pro02-publish/publish.sh` пароль берётся из `ART_PASSWORD`.

Перед запуском `pipeline.sh`:

```bash
export ART_PASSWORD='ArtifactoryLab2026!'
./pipeline.sh 1.3.0
```

Пароль `ArtifactoryLab2026!` относится к локальному учебному стенду.
