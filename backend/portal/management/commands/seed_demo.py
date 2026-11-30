from django.core.management.base import BaseCommand
from portal.models import User, LandPlot, Farm, News
class Command(BaseCommand):
    help = "Создаёт демонстрационные объявления и новости"
    def handle(self, *args, **kwargs):
        user, created = User.objects.get_or_create(username="demo_owner", defaults={
            "full_name":"Иван Петров", "phone":"+7 900 000-00-00", "region":"Краснодарский край", "role":"owner"})
        if created: user.set_password("Demo12345"); user.save()
        LandPlot.objects.get_or_create(title="Плодородный участок у станицы", defaults={
            "region":"Краснодарский край", "district":"Динской район", "area_ha":42.5,
            "price":5200000, "soil_quality":"Чернозём", "previous_crops":"Пшеница, подсолнечник",
            "yield_t_ha":3.8, "communications":"Подъездная дорога, электричество рядом",
            "description":"Ровный участок сельскохозяйственного назначения. Демонстрационное объявление.",
            "owner":user})
        LandPlot.objects.get_or_create(title="Земля под зерновые культуры", defaults={
            "region":"Ростовская область", "district":"Азовский район", "area_ha":68,
            "price":7100000, "soil_quality":"Чернозём", "previous_crops":"Ячмень",
            "yield_t_ha":3.2, "communications":"Грунтовая дорога",
            "description":"Участок для сельскохозяйственного использования.", "owner":user})
        Farm.objects.get_or_create(title="Фермерское хозяйство «Колос»", defaults={
            "region":"Ставропольский край", "area_ha":12, "price":12500000,
            "buildings_count":4, "workers_capacity":18, "livestock_capacity":60,
            "livestock_type":"КРС", "water_connected":True, "electricity_connected":True,
            "equipment":"Трактор, зернохранилище, система полива", "description":"Демонстрационная ферма.", "owner":user})
        News.objects.get_or_create(title="Развитие сельских территорий", defaults={
            "body":"Информационная карточка о мерах поддержки и развитии инфраструктуры села.",
            "is_project":True})
        News.objects.get_or_create(title="Новые возможности для аграриев", defaults={
            "body":"Следите за обновлениями программ поддержки сельского хозяйства.",
            "is_project":False})
        self.stdout.write(self.style.SUCCESS("Демонстрационные данные добавлены. Пользователь: demo_owner / Demo12345"))
