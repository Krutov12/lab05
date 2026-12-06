# lab05 — образ и сеть

![macOS](https://img.shields.io/badge/macOS-ARM64-111111?logo=apple&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-29.2.1-2496ED?logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)

Образ `hello`, пользователь не root, лимит памяти и своя сеть. Команды сняты на Docker Desktop 29.2.1. Чужого образа `geminishkv/hello-appsec-world` в реестре нет, пуш не делался.

## Состав

```text
lab05
├── source
│   ├── Dockerfile
│   ├── hello.py
│   ├── requirements.txt
│   └── .dockerignore
├── server
├── client
└── docker-compose.yml
```

`source/Dockerfile` заканчивается `USER appuser` (uid 10001). До этой строки тот же образ отвечал `uid=0(root)`.

## Обвязка

В корне: `LICENSE` (MIT, 2026, Крутов Алексей), `NOTICE`, `SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`.

## Проверка

```bash
docker compose config
```
