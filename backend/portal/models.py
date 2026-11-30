import uuid
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator

class User(AbstractUser):
    ROLE_CHOICES = [
        ("owner", "Собственник"), ("farmer", "Фермер"),
        ("official", "Чиновник"), ("admin", "Администратор"),
    ]
    full_name = models.CharField("ФИО", max_length=180, blank=True)
    phone = models.CharField("Телефон", max_length=20, blank=True)
    region = models.CharField("Регион", max_length=120, blank=True)
    role = models.CharField("Роль", max_length=20, choices=ROLE_CHOICES, default="owner")

    def __str__(self):
        return self.full_name or self.username

class LandPlot(models.Model):
    STATUS = [("available", "В продаже"), ("reserved", "Зарезервирован"), ("sold", "Продан")]
    title = models.CharField("Название участка", max_length=180)
    region = models.CharField("Регион", max_length=120)
    district = models.CharField("Район/населённый пункт", max_length=160, blank=True)
    area_ha = models.DecimalField("Площадь, га", max_digits=12, decimal_places=2, validators=[MinValueValidator(0.01)])
    price = models.DecimalField("Цена, руб.", max_digits=14, decimal_places=2, validators=[MinValueValidator(0)])
    soil_quality = models.CharField("Качество почвы", max_length=80, blank=True)
    previous_crops = models.CharField("Предыдущие культуры", max_length=180, blank=True)
    yield_t_ha = models.DecimalField("Урожайность, т/га", max_digits=7, decimal_places=2, null=True, blank=True)
    communications = models.CharField("Коммуникации", max_length=180, blank=True)
    description = models.TextField("Описание", blank=True)
    cadastral_demo_number = models.CharField("Демонстрационный гос. номер", max_length=40, blank=True)
    status = models.CharField("Статус", max_length=20, choices=STATUS, default="available")
    owner = models.ForeignKey(User, on_delete=models.PROTECT, related_name="land_plots")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

class Farm(models.Model):
    title = models.CharField("Название фермы", max_length=180)
    region = models.CharField("Регион", max_length=120)
    area_ha = models.DecimalField("Площадь, га", max_digits=12, decimal_places=2)
    price = models.DecimalField("Цена, руб.", max_digits=14, decimal_places=2)
    buildings_count = models.PositiveIntegerField("Количество помещений", default=0)
    workers_capacity = models.PositiveIntegerField("Вместимость работников", default=0)
    livestock_capacity = models.PositiveIntegerField("Вместимость скота", default=0)
    livestock_type = models.CharField("Виды скота", max_length=160, blank=True)
    water_connected = models.BooleanField("Подключена вода", default=False)
    electricity_connected = models.BooleanField("Подключено электричество", default=False)
    equipment = models.TextField("Техника и оборудование", blank=True)
    description = models.TextField("Описание", blank=True)
    owner = models.ForeignKey(User, on_delete=models.PROTECT, related_name="farms")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class News(models.Model):
    title = models.CharField("Заголовок", max_length=200)
    body = models.TextField("Текст")
    is_project = models.BooleanField("Национальный проект", default=False)
    published_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title

class RegistrationRequest(models.Model):
    STATUS = [("new", "Новая"), ("review", "На рассмотрении"), ("approved", "Одобрена"), ("rejected", "Отклонена")]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="registration_requests")
    land = models.ForeignKey(LandPlot, on_delete=models.CASCADE, related_name="registration_requests")
    requested_number = models.CharField(max_length=40, blank=True)
    status = models.CharField(max_length=20, choices=STATUS, default="new")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"Заявка №{self.pk} — {self.land.title}"
