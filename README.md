# Iris ML API

Практичний проєкт №4. HTTP API для класифікації квітів Iris за чотирма числовими ознаками. Модель найближчого центроїда навчається на наборі даних Iris (Fisher, scikit-learn).

## API

- `GET /health` — стан сервісу та точність моделі.
- `POST /predict` — прогноз класу. Приклад JSON: `{"features":[5.1,3.5,1.4,0.2]}`.

## Запуск

```bash
docker build -t nure-iris-api .
docker run --rm -p 8000:8000 nure-iris-api
```

Тести: `docker run --rm nure-iris-api python -m unittest -v`.

## CI

GitHub Actions запускає збірку Docker-образу та тести за подією pull request. Для локального CI використовуються Gitea, Jenkins та Jenkinsfile; запуск налаштовується через webhook pull request.

Gitea і Jenkins запускаються командою `docker compose up -d --build` та доступні за адресами http://localhost:3000 і http://localhost:8081 відповідно. Доступ Jenkins до Docker socket передбачено лише для локального навчального стенда.

Example prediction: setosa.

CI verification.

Webhook CI test.
