# 📖 Django REST API — Документация (по `urls.py`)

## 🌐 Эндпоинты API

### 👤 Accounts (аккаунты)
Базовый URL: `/api/`

| Метод | Путь       | Название эндпоинта | Описание                |
|-------|------------|-----------------|------------------------|
| POST  | sign-up    | register        | Регистрация пользователя |
| POST  | sign-in    | login           | Авторизация (логин)     |
| POST  | sign-out   | logout          | Выход (логаут)          |

---

### 📦 Catalog (каталог)
Базовый URL: `/api/`

| Метод | Путь                 | Название эндпоинта | Описание                       |
|-------|--------------------|-----------------|-------------------------------|
| GET   | categories          | categories      | Список категорий               |
| GET   | catalog             | catalog         | Список всех товаров            |
| GET   | products/popular    | popular         | Популярные товары              |
| GET   | products/limited    | limited         | Ограниченные товары            |
| GET   | sales               | sales           | Список акций                   |
| GET   | banners             | banners         | Баннеры для главной страницы   |

---

### 🛒 Basket (корзина)
Базовый URL: `/api/`

| Метод | Путь              | Название эндпоинта | Описание                 |
|-------|-----------------|-----------------|-------------------------|
| GET/POST  | basket/          | basket-list      | Список корзины / добавить товар |
| GET/PUT/DELETE | basket/<int:pk>/ | basket-detail    | Детали конкретного товара в корзине |

---

### 📑 Order (заказы)
Базовый URL: `/api/`

| Метод | Путь               | Название эндпоинта | Описание                 |
|-------|------------------|-----------------|-------------------------|
| GET/POST | orders           | orders           | Список заказов / создание заказа |
| GET/PUT/DELETE | orders/<int:id> | order-detail     | Детали конкретного заказа       |

---

### 💳 Payment (оплата)
Базовый URL: `/api/`

| Метод | Путь               | Название эндпоинта | Описание                 |
|-------|------------------|-----------------|-------------------------|
| POST  | payment/<str:id>/ | post_payment     | Инициировать оплату заказа |

---

### 👥 Profile (профиль пользователя)
Базовый URL: `/api/`

| Метод | Путь               | Название эндпоинта | Описание                       |
|-------|------------------|-----------------|-------------------------------|
| GET/PUT | profile          | get_profile     | Просмотр и обновление профиля  |
| PUT    | profile/password  | profile-password| Изменение пароля              |
| PUT    | profile/avatar    | profile-avatar  | Обновление аватара пользователя |

---

### 📦 Product (товары)
Базовый URL: `/api/`

| Метод | Путь                  | Название эндпоинта       | Описание                    |
|-------|---------------------|------------------------|----------------------------|
| GET   | product/<int:id>     | get_product__id_       | Получить детали товара      |
| POST  | product/<int:id>/review | post_product__id__review | Добавить отзыв к товару     |

---

### 🏷️ Tags (теги)
Базовый URL: `/api/`

| Метод | Путь               | Название эндпоинта | Описание                 |
|-------|------------------|-----------------|-------------------------|
| GET   | tags             | get_tags        | Список всех тегов        |

---

### 🏠 Frontend (шаблоны страниц)
Базовый URL: `/`

| Путь                     | Шаблон HTML                     | Описание страницы               |
|---------------------------|--------------------------------|--------------------------------|
| /                         | index.html                     | Главная страница               |
| /about/                   | about.html                     | О странице                     |
| /cart/                    | cart.html                      | Корзина                        |
| /catalog/                 | catalog.html                   | Каталог товаров                |
| /catalog/<int:id>/        | catalog.html                   | Каталог с фильтром по ID      |
| /history-order/           | historyorder.html              | История заказов                |
| /order-detail/<int:id>/   | oneorder.html                  | Детали одного заказа           |
| /orders/<int:id>/         | order.html                     | Страница заказа                |
| /payment/<int:id>/        | payment.html                   | Оплата заказа                  |
| /payment-someone/         | paymentsomeone.html            | Чужая оплата                   |
| /product/<int:id>/        | product.html                   | Страница товара                |
| /profile/                 | profile.html                   | Профиль пользователя           |
| /progress-payment/        | progressPayment.html           | Прогресс оплаты                |
| /sale/                    | sale.html                      | Акции                           |
| /sign-in/                 | signIn.html                    | Вход                            |
| /sign-up/                 | signUp.html                    | Регистрация                     |

---

## 📂 Структура маршрутов
```plaintext
project/urls.py
├── admin/          -> django admin
├── ''               -> frontend.urls
├── api/accounts/    -> accounts.urls
├── api/catalog/     -> catalog.urls
├── api/basket/      -> basket.urls
├── api/order/       -> order.urls
├── api/payment/     -> payment.urls
├── api/profile_app/ -> profile_app.urls
├── api/product/     -> product.urls
├── api/tags/        -> tags.urls
