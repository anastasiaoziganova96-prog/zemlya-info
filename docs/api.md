<h1>Документация API</h1><p>Базовый адрес: <code>http://127.0.0.1:8000/api/</code></p><h2>Аутентификация и профиль</h2> <table> <tr><th>Метод</th><th>Endpoint</th><th>Назначение</th><th>Доступ</th></tr> <tr><td>POST</td><td>/register/</td><td>Регистрация</td><td>Все</td></tr> <tr><td>GET</td><td>/me/</td><td>Профиль текущего пользователя</td><td>Авторизованные</td></tr> <tr><td>POST</td><td>/login/</td><td>Вход (если реализован)</td><td>Все</td></tr> <tr><td>POST</td><td>/logout/</td><td>Выход (если реализован)</td><td>Авторизованные</td></tr> </table><p><b>Пример регистрации:</b></p> <pre> POST /api/register/ Content-Type: application/json
{
"username": "farmer_demo",
"password": "farmer123",
"full_name": "Иванов И.И.",
"phone": "+79990000000",
"region": "Краснодарский край",
"role": "farmer"
}
</pre>

<p><b>Пример ответа:</b></p> <pre> { "id": 7, "username": "farmer_demo", "full_name": "Иванов И.И.", "region": "Краснодарский край", "role": "farmer" } </pre><h2>Земельные участки (LandPlot)</h2> <table> <tr><th>Метод</th><th>Endpoint</th><th>Назначение</th><th>Доступ</th></tr> <tr><td>GET</td><td>/lands/</td><td>Список участков</td><td>Все</td></tr> <tr><td>POST</td><td>/lands/</td><td>Создать участок</td><td>Авторизованные</td></tr> <tr><td>GET</td><td>/lands/{id}/</td><td>Детали участка</td><td>Все</td></tr> <tr><td>PATCH/PUT/DELETE</td><td>/lands/{id}/</td><td>Изменить/удалить участок</td><td>Владелец/админ</td></tr> </table><p><b>Фильтры каталога:</b> <code>?region=Краснодарский&amp;search=чернозём&amp;max_price=7000000</code></p><p><b>Пример создания участка:</b></p> <pre> POST /api/lands/ Authorization: Bearer &lt;token&gt; Content-Type: application/json
{
"title": "Участок 12 га",
"region": "Краснодарский край",
"area_ha": 12.00,
"price": 7000000.00,
"soil_quality": "high",
"status": "published"
}
</pre>

<p><b>Пример ответа:</b></p> <pre> { "id": 15, "title": "Участок 12 га", "region": "Краснодарский край", "area_ha": "12.00", "price": "7000000.00", "soil_quality": "high", "yield_t_ha": null, "status": "published", "owner_id": 7, "created_at": "2026-12-22T10:00:00Z" } </pre><h2>Фермы (Farm)</h2> <table> <tr><th>Метод</th><th>Endpoint</th><th>Назначение</th><th>Доступ</th></tr> <tr><td>GET</td><td>/farms/</td><td>Список ферм</td><td>Все</td></tr> <tr><td>POST</td><td>/farms/</td><td>Создать ферму</td><td>Авторизованные (владелец)</td></tr> <tr><td>GET</td><td>/farms/{id}/</td><td>Детали фермы</td><td>Все</td></tr> <tr><td>PATCH/PUT/DELETE</td><td>/farms/{id}/</td><td>Изменить/удалить</td><td>Владелец/админ</td></tr> </table><h2>Новости (News)</h2> <table> <tr><th>Метод</th><th>Endpoint</th><th>Назначение</th><th>Доступ</th></tr> <tr><td>GET</td><td>/news/</td><td>Новости и проекты</td><td>Все</td></tr> <tr><td>POST</td><td>/news/</td><td>Создать новость</td><td>Админ</td></tr> <tr><td>GET</td><td>/news/{id}/</td><td>Детали новости</td><td>Все</td></tr> </table><h2>Заявка на демонстрационный номер</h2> <table> <tr><th>Метод</th><th>Endpoint</th><th>Назначение</th><th>Доступ</th></tr> <tr><td>POST</td><td>/lands/{id}/request-number/</td><td>Запрос демонстрационного номера</td><td>Владелец</td></tr> <tr><td>GET</td><td>/registration-requests/</td><td>Список заявок</td><td>Авторизованные</td></tr> <tr><td>POST</td><td>/registration-requests/</td><td>Создание заявки</td><td>Авторизованные</td></tr> <tr><td>PATCH</td><td>/registration-requests/{id}/</td><td>Изменить статус</td><td>Должностное лицо/админ</td></tr> </table><p><b>Пример запроса номера:</b></p> <pre> POST /api/lands/15/request-number/ Authorization: Bearer &lt;token&gt; </pre><p><b>Пример ответа:</b></p> <pre> { "id": 42, "user_id": 7, "land_id": 15, "requested_number": "DEMO-2026-00042", "status": "pending", "created_at": "2026-12-22T10:05:00Z" } </pre><h2>Калькулятор оценки</h2> <table> <tr><th>Метод</th><th>Endpoint</th><th>Назначение</th><th>Доступ</th></tr> <tr><td>POST</td><td>/estimate-land/</td><td>Расчёт стоимости</td><td>Все</td></tr> </table><p><b>Пример запроса:</b></p> <pre> POST /api/estimate-land/ Content-Type: application/json
{
"area_ha": 12.00,
"soil_quality": "high",
"region": "Краснодарский край"
}
</pre>

<!-- review 2026-12-22 -->
docs: review api documentation


<p><b>Пример ответа:</b></p> <pre> { "estimated_price": 7800000.00, "currency": "RUB", "formula": "area_ha * base_rate * soil_coefficient" } </pre><h2>Примечания по интеграции</h2> <p>Для интерактивного интерфейса в прототипе используется API fetch-запросами. Для полноценной авторизации React-приложения рекомендуется дополнить интеграцию CSRF/session или внедрить JWT и хранить токены безопасным способом. Все endpoint'ы возвращают JSON; ошибки валидации возвращаются с кодом 400 и структурой <code>{"field": ["сообщение"]}</code>. Права доступа проверяются на стороне backend через DRF Permissions.</p>
