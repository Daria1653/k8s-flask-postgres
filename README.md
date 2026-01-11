# Kubernetes Flask + PostgreSQL

REST API на Flask з PostgreSQL, розгорнутий у Kubernetes з використанням emptyDir та hostPath volumes.

## Архітектура

### Pod 1: flask-pod
- **flask-app**: Flask REST API
- **log-reader**: Читає логи з emptyDir volume
- **Volumes**:
  - `emptyDir` для обміну логами між контейнерами
  - `hostPath` для збереження логів на ноді

### Pod 2: postgres-pod
- **postgres**: PostgreSQL база даних
- **backup**: Створює бекапи кожні 30 секунд
- **Volumes**:
  - `hostPath` для збереження даних БД на ноді

## Встановлення
```bash
brew install kubectl minikube
minikube start --driver=docker
```

## Запуск
```bash
./deploy.sh
```

## Тестування
```bash
kubectl port-forward svc/flask-service 5000:5000 &

curl http://127.0.0.1:5000/users
curl -X POST http://127.0.0.1:5000/users -H "Content-Type: application/json" -d '{"name": "Test", "email": "test@test.com"}'
curl http://127.0.0.1:5000/users
```

## Перевірка volumes
```bash
kubectl exec flask-pod -c flask-app -- cat /logs/app.log
kubectl exec postgres-pod -c backup -- cat /backup/backup.log
```

## Endpoints

- `GET /users` - отримати користувачів
- `POST /users` - створити користувача
- `DELETE /users/<id>` - видалити користувача
