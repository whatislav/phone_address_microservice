# Phone Address Microservice

Простой сервис на FastAPI для хранения связок телефон-адрес в Redis.

Архитектура: слоистая `router` → `service` → `repository` с зависимостями через DI.

## Авторизация
Так как микросервис содержит личную информацию (телефон, адрес), он должен быть защищен.
Добавил простую авторизацию через апи кей с возможность добавления других методов авторизации.

Используйте заголовок `X-API-Key` (по умолчанию `dev-key`, можно переопределить `API_KEY` в переменных окружения).
```bash
curl -H "X-API-Key: dev-key" http://localhost:8000/phones/123
```

## Структура проекта
- `src/` — код сервиса (модули `phone`, `health`, `auth`).
- `requirements/` — зависимости (`base`, `dev`, `prod`). По умолчанию в requirements.txt прописано dev окружение.
- `tests/` — автотесты по модулям.

## Запуск в Docker
```bash
docker compose up --build
```
API будет доступно на `http://localhost:8000`.

## Эндпоинты
- `GET /phones/{phone}` — вернуть связку; 404 если нет.
- `POST /phones` — создать связку `{phone, address}`; 409 если телефон уже есть.
- `PUT /phones/{phone}` — обновить адрес; 404 если нет телефона.
- `DELETE /phones/{phone}` — удалить; 204 при успехе, 404 если нет.
- `GET /health` — проверка доступности сервиса и Redis (без авторизации).

Swagger: `http://localhost:8000/docs`. Практиковал защиту /docs от несанкционированного доступа снаружи с помощью middleware, здесь это избыток, но на всякий случай привел код ниже:


```python
class ApidocBasicAuthMiddleware(BaseHTTPMiddleware):
    """Middleware for basic auth for docs."""

    def __init__(self, app, username: str, password: str):
        """Initialize middleware."""
        super().__init__(app)
        self.username = username
        self.password = password

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint):
        """
        Checks that request was sent by one of three urls, then checks credentials.

        Args:
            request: requests to get information about authorization from.
            call_next: ends authorization.

        Returns:
            call_next with request
        """
        if (
            request.url.path.endswith("/docs")
            or request.url.path.endswith("/openapi.json")
            or request.url.path.endswith("/redoc")
        ):
            auth_header = request.headers.get("Authorization")
            if auth_header:
                scheme, credentials = auth_header.split()
                if scheme.lower() == "basic":
                    decoded = base64.b64decode(credentials).decode("ascii")
                    user, pwd = decoded.split(":")
                    correct_username = secrets.compare_digest(user, self.username)
                    correct_password = secrets.compare_digest(pwd, self.password)
                    if correct_username and correct_password:
                        return await call_next(request)
            response = Response(content="Unauthorized", status_code=401)
            response.headers["WWW-Authenticate"] = "Basic"
            return response
        return await call_next(request)
```
далее в main прописываем 
```python
app.add_middleware(
    ApidocBasicAuthMiddleware,
    username=settings.DOCS_USERNAME,
    password=settings.DOCS_PASSWORD,
)
```

P.S. один из коммитов сделан аккаунтом, через который в GitHub залогинено IDE
