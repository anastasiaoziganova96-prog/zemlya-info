# Логическая модель данных
# ER-диаграмма

```mermaid
erDiagram
    User {
        int id PK
        string username
        string password
        string full_name
        string phone
        string region
        string role
    }
    LandPlot {
        int id PK
        int owner_id FK
        string title
        string region
        decimal area_ha
        decimal price
        string soil_quality
        string previous_crops
        decimal yield_t_ha
        string status
    }
    Farm {
        int id PK
        int owner_id FK
        string title
        string region
        decimal area_ha
        decimal price
        int buildings_count
        int workers_capacity
        int livestock_capacity
        string equipment
    }
    News {
        int id PK
        string title
        text body
        boolean is_project
        datetime published_at
    }
    RegistrationRequest {
        int id PK
        int user_id FK
        int land_id FK
        string requested_number
        string status
        datetime created_at
    }
    User ||--o{ LandPlot : "владеет"
    User ||--o{ Farm : "размещает"
    User ||--o{ RegistrationRequest : "создаёт"
    LandPlot ||--o{ RegistrationRequest : "история заявок"
```

## Сущности
- **User** — пользователь портала. PK: id. Атрибуты: username, password (хеш), full_name, phone, region, role.
- **LandPlot** — земельный участок. PK: id. FK: owner_id → User.id. Атрибуты: title, region, area_ha, price, soil_quality, previous_crops, yield_t_ha, status.
- **Farm** — фермерское хозяйство. PK: id. FK: owner_id → User.id. Атрибуты: title, region, area_ha, price, buildings_count, workers_capacity, livestock_capacity, equipment.
- **News** — новость или национальный проект. PK: id. Атрибуты: title, body, is_project, published_at.
- **RegistrationRequest** — заявка на демонстрационный номер. PK: id. FK: user_id → User.id; land_id → LandPlot.id. Атрибуты: requested_number, status, created_at.

## Связи
- User 1:N LandPlot — пользователь может владеть несколькими объявлениями.
- User 1:N Farm — пользователь может размещать несколько хозяйств.
- User 1:N RegistrationRequest — пользователь может создавать несколько заявок.
- LandPlot 1:N RegistrationRequest — для участка может существовать история заявок.

## Словарь данных (фрагмент)
| Сущность | Атрибут | Тип | Обязательность | Назначение |
|---|---|---|---|---|
| User | role | varchar(20) | Да | Роль пользователя |
| LandPlot | area_ha | decimal(12,2) | Да | Площадь в гектарах |
| LandPlot | price | decimal(14,2) | Да | Цена объявления |
| LandPlot | yield_t_ha | decimal(7,2) | Нет | Урожайность |
| Farm | livestock_capacity | integer | Да | Вместимость скота |
| RegistrationRequest | status | varchar(20) | Да | Состояние заявки |

Комментарий:

Модель включает пять сущностей предметной области — User, LandPlot, Farm, News, RegistrationRequest, что превышает минимальное требование PDF в четыре сущности (не считая пользователя). Связи имеют кратность 1:N: пользователь владеет многими участками и фермами, создаёт много заявок; участок имеет историю заявок. Ограничения целостности: внешние ключи owner_id, user_id, land_id; статус заявки и роль пользователя — перечисления; area_ha и price обязательны и положительны. Модель поддерживает основной бизнес-процесс: собственник создаёт LandPlot или Farm, фермер подаёт RegistrationRequest на участок, должностное лицо меняет status. Сущности реализованы в backend/portal/models.py; миграции создают таблицы portal_user, portal_landplot, portal_farm, portal_news, portal_registrationrequest. SQLite используется для локальной разработки; при развитии GIS-функций рекомендуется PostgreSQL/PostGIS. Сущности News и Farm включены в модель данных, хотя на стартовом экране прототипа основной рабочий каталог сосредоточен на земельных участках. ER-диаграмма согласована с Django-моделями, DFD (хранилища D1, D2) и API-документацией.

<!-- review 2026-12-22 -->
docs: fix typo in data model
