# Матрица трассируемости

Функции IDEF0

Артефакт / функция	Описание	Реализация
A1 Управление пользователями	Регистрация и роли	User, RegisterView, /api/register/
A2 Каталог земель	Хранение участков	LandPlot, /api/lands/
A2 Каталог ферм	Хранение хозяйств	Farm, /api/farms/
A3 Заявка на номер	Проверка владельца и генерация номера	RegistrationRequest, /api/lands/{id}/request-number/
A4 Новости	Публикация новостей/проектов	News, /api/news/
A4 Калькулятор	Оценка по площади и коэффициентам	/api/estimate-land/
Пользовательские сценарии

Сценарий	Описание	Реализация
UC-01 Поиск	Фильтрация каталога	LandPlotViewSet.get_queryset, React catalog
UC-02 Объявление	Создание объекта	POST /api/lands/, форма React
UC-03 Номер	Создание заявки	request_demo_number
Сущности ER-модели

Сущность	Где описана	Django-модель / таблица БД
User	data-model.md	portal/models.py::User, portal_user
LandPlot	data-model.md	portal/models.py::LandPlot, portal_landplot
Farm	data-model.md	portal/models.py::Farm, portal_farm
News	data-model.md	portal/models.py::News, portal_news
RegistrationRequest	data-model.md	portal/models.py::RegistrationRequest, portal_registrationrequest
Потоки данных DFD

Поток / процесс	Где описан	Реализация
P1 Получить данные объявления	dfd.md	LandPlotViewSet.create
P2 Проверить пользователя и данные	dfd.md	LandPlotSerializer.validate(), Permissions
P3 Сохранить участок	dfd.md	LandPlot.objects.create
P4 Выдать результат публикации	dfd.md	DRF Response
D1 Пользователи	dfd.md	таблица portal_user
D2 Земельные участки	dfd.md	таблица portal_landplot
Задачи BPMN

Задача	Где описана	Реализация
Заполнить объявление	bpmn.md	React форма CreateLandPlot (действие человека)
Проверить авторизацию	bpmn.md	DRF IsAuthenticated
Проверить поля объявления	bpmn.md	LandPlotSerializer.validate()
Сохранить участок	bpmn.md	POST /api/lands/
Вернуть ошибки валидации	bpmn.md	DRF 400 response, React error display
Перспективное развитие

Артефакт	Статус
GIS-карта с точными границами	Не реализовано (перспектива)
ЕГРН / Госуслуги / ФНС	Не реализовано (перспектива)
AI-помощник	Не реализовано (перспектива)
