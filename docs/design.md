# PicText Studio — Design Document

## 1.1. Пользовательские сценарии

### Сценарий 1: Создание мема из шаблона
**Как** пользователь соцсетей,  **я хочу** быстро создать смешную картинку из готового шаблона, **чтобы** поделиться ей с друзьями.

**Шаги:**
1. Пользователь заходит на главную страницу
2. Выбирает понравившийся шаблон из галереи
3. В редакторе меняет текст на свой
4. Добавляет стикеры или фигуры по желанию
5. Нажимает «Скачать» или «Поделиться»
6. Получает готовое изображение или ссылку

### Сценарий 2: Сохранение истории работы
**Как** зарегистрированный пользователь, **я хочу** видеть историю своих созданных картинок, **чтобы** вернуться к ним позже или создать вариацию.

**Шаги:**
1. Пользователь входит в аккаунт
2. Создаёт и сохраняет несколько рендеров
3. Переходит в раздел «История»
4. Видит список всех созданных картинок
5. Может скачать повторно или «лайкнуть» для быстрого доступа
6. Может открыть старую картинку в редакторе как основу для новой (remix)

### Сценарий 3: Публичный шаринг
**Как** пользователь, **я хочу** поделиться созданной картинкой внешним людям, **чтобы** они увидели результат без регистрации.

**Шаги:**
1. Пользователь создаёт изображение
2. Нажимает кнопку «Поделиться»
3. Выбирает «Скопировать ссылку» или шаринг в мессенджер
4. Получает публичную ссылку вида `/shared/{id}`
5. При открытии ссылки — отображается картинка с автором

---

## 1.2. Функциональные требования

### Обязательные (MVP)

| Функция | Frontend | Backend |
|---------|----------|---------|
| Галерея шаблонов | ✅ Отображение сеткой, фильтры по категориям | ✅ CRUD для шаблонов, хранение метаданных |
| Canvas-редактор | ✅ Драг-н-дроп текста, стикеры, фигуры | — |
| Живое превью | ✅ Рендер на canvas с мгновенным обновлением | — |
| Серверный рендер | ✅ Отправка данных, отображение результата | ✅ Pillow + cairosvg для PNG/JPEG |
| История рендеров | ✅ Страница с гридом, пагинация | ✅ Хранение в PostgreSQL |
| Гостевой режим | ✅ Сессия в localStorage | ✅ Session UUID |
| Регистрация/вход | ✅ Формы, JWT токены | ✅ bcrypt + python-jose |
| Профиль | ✅ Инфо, аватар, счётчик | ✅ Эндпоинты /users/me |
| Публичные ссылки | ✅ Кнопка поделиться, модал | ✅ SharedImage, OG meta |
| Админ-панель | ✅ Dashboard, CRUD шаблонов | ✅ require_admin, статистика |

### Опциональные (Nice to have)

| Функция | Описание | Статус |
|---------|----------|--------|
| AI-генерация фонов | Интеграция с DALL-E/Stable Diffusion | ❌ Не реализовано |
| Собственные шаблоны | Пользователь загружает свои фоны | ❌ Не реализовано |
| Анимированные шаблоны | GIF/видео шаблоны | ❌ Не реализовано |
| Комментарии | Обсуждение под shared images | ❌ Не реализовано |
| Webhooks | Уведомления о событиях для интеграций | ✅ Частично |

---

## 1.3. Проектирование API

### Авторизация

| Метод | Путь | Описание | Auth |
|-------|------|----------|------|
| POST | `/api/auth/register` | Регистрация | — |
| POST | `/api/auth/login` | Вход, получение токенов | — |
| POST | `/api/auth/refresh` | Обновление access token | — |
| POST | `/api/auth/logout` | Выход (инвалидация refresh) | ✅ JWT |

### Пользователи

| Метод | Путь | Описание | Auth |
|-------|------|----------|------|
| GET | `/api/users/me` | Информация о текущем | ✅ JWT |
| PUT | `/api/users/me` | Обновление профиля | ✅ JWT |
| POST | `/api/users/me/image` | Загрузка аватара | ✅ JWT |
| GET | `/api/users/me/image` | Получение аватара | ✅ JWT |

### Шаблоны

| Метод | Путь | Описание | Auth |
|-------|------|----------|------|
| GET | `/api/templates` | Список активных шаблонов | — |
| GET | `/api/templates/{id}` | Детали шаблона | — |
| POST | `/api/admin/templates` | Создание | ✅ Admin |
| PUT | `/api/admin/templates/{id}` | Обновление | ✅ Admin |
| DELETE | `/api/admin/templates/{id}` | Soft delete | ✅ Admin |

### Рендер

| Метод | Путь | Описание | Auth |
|-------|------|----------|------|
| POST | `/api/render` | Создание рендера | — / ✅ JWT |
| GET | `/api/render/{id}/download` | Скачивание файла | — |

### История

| Метод | Путь | Описание | Auth |
|-------|------|----------|------|
| GET | `/api/history/me` | История авторизованного | ✅ JWT |
| GET | `/api/history/{session_id}` | История гостевой | — |
| POST | `/api/history/remix` | Создать на основе | — / ✅ JWT |

### Избранное

| Метод | Путь | Описание | Auth |
|-------|------|----------|------|
| GET | `/api/favorites` | Список избранного | ✅ JWT |
| POST | `/api/favorites` | Добавить в избранное | ✅ JWT |
| DELETE | `/api/favorites/by-render/{id}` | Удалить из избранного | ✅ JWT |
| GET | `/api/favorites/check/{id}` | Проверка статуса | ✅ JWT |

### Shared Images

| Метод | Путь | Описание | Auth |
|-------|------|----------|------|
| POST | `/api/shared` | Создать публичную ссылку | — / ✅ JWT |
| GET | `/api/shared/{id}` | Получить данные | — |
| GET | `/api/shared/{id}/embed` | Embed-страница | — |

### Админка

| Метод | Путь | Описание | Auth |
|-------|------|----------|------|
| GET | `/api/admin/stats/dashboard` | Обзорная статистика | ✅ Admin |
| GET | `/api/admin/users` | Список пользователей | ✅ Admin |
| POST | `/api/admin/users/{id}/block` | Блокировка | ✅ Admin |
| GET | `/api/admin/stats/renders` | Рендеры по дням | ✅ Admin |
| GET | `/api/admin/stats/popular-templates` | Популярные шаблоны | ✅ Admin |

---

## 1.4. Модель данных

### Users
```json
{
  "id": "uuid",
  "email": "string (unique)",
  "password_hash": "string",
  "name": "string",
  "role": "user | admin",
  "is_blocked": "boolean",
  "avatar_path": "string | null",
  "created_at": "datetime"
}
```

### Templates
```json
{
  "id": "uuid",
  "name": "string",
  "slug": "string (unique)",
  "category": "string",
  "image_path": "string",
  "width": "integer",
  "height": "integer",
  "text_zones": "json",
  "is_active": "boolean",
  "created_at": "datetime"
}
```

### RenderHistory
```json
{
  "id": "uuid",
  "session_id": "string | null",
  "owner_id": "uuid | null",
  "template_id": "uuid",
  "text_blocks": "json",
  "sticker_blocks": "json",
  "shape_blocks": "json",
  "image_path": "string",
  "remix_parent_id": "uuid | null",
  "created_at": "datetime"
}
```

### Favorites
```json
{
  "id": "uuid",
  "user_id": "uuid",
  "render_history_id": "uuid",
  "created_at": "datetime"
}
```

### SharedImages
```json
{
  "id": "uuid",
  "render_history_id": "uuid",
  "author_id": "uuid | null",
  "share_token": "string (unique)",
  "created_at": "datetime"
}
```

---

## 1.5. Ключевые технические решения

### Стек технологий

| Компонент | Выбор | Обоснование |
|-----------|-------|-------------|
| **Frontend** | React 18 + Vite | Быстрый HMR, оптимизированная сборка, популярность |
| **Стили** | Tailwind CSS + shadcn/ui | Utility-first, готовые доступные компоненты |
| **Backend** | FastAPI | Асинхронность, автоматическая документация, type hints |
| **База данных** | PostgreSQL 17 | Надёжность, JSONB для гибких структур, полнотекстовый поиск |
| **ORM** | SQLAlchemy 2.0 | Асинхронная поддержка, type-safe queries |
| **Миграции** | Alembic | Стандарт для SQLAlchemy, версионирование схемы |
| **Кэш** | Redis 7 | TTL для статистики, сессии, rate limiting |
| **Рендер** | Pillow + cairosvg | Pillow — стандарт для PIL, cairosvg для SVG→PNG |
| **Авторизация** | JWT (python-jose) | Stateless, распространённый стандарт |
| **Хеширование** | bcrypt | Рекомендуется для паролей, adjustable cost |
| **Валидация** | Pydantic v2 | Интеграция с FastAPI, производительность |
| **Тесты** | pytest + testcontainers | Интеграционные тесты с реальными сервисами |
| **Линтер** | ruff | Единый инструмент (lint + format), скорость |
| **Type check** | mypy | Строгая типизация, выявление ошибок на этапе CI |
| **CI/CD** | GitLab CI | Контейнеризация, кэширование, уведомления |

### Архитектурные решения

1. **Слои приложения (Backend)**
   - `routers/` — HTTP endpoints, валидация входных данных
   - `services/` — бизнес-логика, оркестрация
   - `repositories/` — доступ к данным, SQL абстракция
   - `models/` — SQLAlchemy ORM модели
   - `schemas/` — Pydantic модели для API

2. **Сессии и гостевой режим**
   - Гостевые рендеры привязаны к session_id (UUID в localStorage)
   - При логине происходит миграция: `owner_id = user.id`

3. **Рендер pipeline**
   - Frontend: live preview на HTML5 Canvas
   - Backend: Pillow для финального рендера (разные шрифты, SVG→PNG)

4. **Масштабирование**
   - Stateless backend (можно horizontal scale)
   - Redis для shared state (кэш, сессии)
   - PostgreSQL для persistent data

5. **Безопасность**
   - CORS ограничен origin'ами
   - Rate limiting на API (TODO)
   - Input validation через Pydantic
   - SQL injection защита через SQLAlchemy ORM
   - XSS защита через экранирование вывода

---

## Дополнительные материалы

- **README.md** — инструкция по запуску
- **AI_REFLECTION.md** — опыт использования AI (см. Часть 3 задания)
- **docs/images/** — скриншоты интерфейса
