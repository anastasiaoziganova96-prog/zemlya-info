# Логическая модель данных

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

Модель реализована в `backend/portal/models.py`. SQLite используется для локальной разработки; при развитии GIS-функций рекомендуется PostgreSQL/PostGIS. Сущности News и Farm включены в модель данных, хотя на стартовом экране прототипа основной рабочий каталог сосредоточен на земельных участках.
