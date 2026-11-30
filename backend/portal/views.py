import uuid
from django.db.models import Q
from rest_framework import viewsets, generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import User, LandPlot, Farm, News, RegistrationRequest
from .serializers import (UserSerializer, RegisterSerializer, LandPlotSerializer,
                          FarmSerializer, NewsSerializer, RegistrationRequestSerializer)
from .permissions import IsOwnerOrReadOnly

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

@api_view(["GET"])
@permission_classes([permissions.IsAuthenticated])
def me(request):
    return Response(UserSerializer(request.user).data)

class LandPlotViewSet(viewsets.ModelViewSet):
    serializer_class = LandPlotSerializer
    permission_classes = [IsOwnerOrReadOnly]
    def get_queryset(self):
        qs = LandPlot.objects.select_related("owner").all()
        region = self.request.query_params.get("region")
        search = self.request.query_params.get("search")
        max_price = self.request.query_params.get("max_price")
        if region: qs = qs.filter(region__icontains=region)
        if search: qs = qs.filter(Q(title__icontains=search) | Q(description__icontains=search) | Q(district__icontains=search))
        if max_price:
            try: qs = qs.filter(price__lte=max_price)
            except ValueError: pass
        return qs
    def perform_create(self, serializer):
        if not self.request.user.is_authenticated:
            from rest_framework.exceptions import NotAuthenticated
            raise NotAuthenticated()
        serializer.save(owner=self.request.user)
    def perform_update(self, serializer):
        serializer.save()

class FarmViewSet(viewsets.ModelViewSet):
    serializer_class = FarmSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
    queryset = Farm.objects.select_related("owner").all()
    def perform_create(self, serializer): serializer.save(owner=self.request.user)

class NewsViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = NewsSerializer
    queryset = News.objects.all().order_by("-published_at")

class RegistrationRequestViewSet(viewsets.ModelViewSet):
    serializer_class = RegistrationRequestSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self):
        if self.request.user.is_staff or self.request.user.role in ["official", "admin"]:
            return RegistrationRequest.objects.select_related("land", "user").all()
        return RegistrationRequest.objects.filter(user=self.request.user)
    def perform_create(self, serializer):
        land = serializer.validated_data["land"]
        if land.owner_id != self.request.user.id and not self.request.user.is_staff:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("Подать заявку может собственник участка.")
        serializer.save(user=self.request.user)

@api_view(["POST"])
@permission_classes([permissions.IsAuthenticated])
def request_demo_number(request, pk):
    try: land = LandPlot.objects.get(pk=pk)
    except LandPlot.DoesNotExist: return Response({"detail":"Участок не найден"}, status=404)
    if land.owner_id != request.user.id and not request.user.is_staff:
        return Response({"detail":"Недостаточно прав"}, status=403)
    if not land.cadastral_demo_number:
        land.cadastral_demo_number = "ЗРФ-" + uuid.uuid4().hex[:8].upper()
        land.save(update_fields=["cadastral_demo_number"])
    obj = RegistrationRequest.objects.create(user=request.user, land=land, requested_number=land.cadastral_demo_number)
    return Response(RegistrationRequestSerializer(obj).data, status=status.HTTP_201_CREATED)

@api_view(["POST"])
@permission_classes([permissions.AllowAny])
def estimate_land(request):
    data = request.data
    try:
        area = float(data.get("area_ha", 0))
        base = float(data.get("base_price_per_ha", 85000))
        condition = float(data.get("condition_factor", 1.0))
        soil = float(data.get("soil_factor", 1.0))
        road = float(data.get("road_factor", 1.0))
        communications = float(data.get("communications_factor", 1.0))
        if area <= 0 or min(base, condition, soil, road, communications) <= 0:
            raise ValueError()
        per_ha = base * condition * soil * road * communications
        return Response({"average_price_per_ha": round(base, 2), "estimated_total": round(area * per_ha, 2),
                         "estimated_price_per_ha": round(per_ha, 2),
                         "notice": "Учебная ориентировочная оценка, не является рыночной или кадастровой стоимостью."})
    except (TypeError, ValueError):
        return Response({"detail":"Проверьте площадь и коэффициенты оценки."}, status=400)
