from rest_framework import serializers
from .models import User, LandPlot, Farm, News, RegistrationRequest

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "full_name", "phone", "region", "role"]

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    class Meta:
        model = User
        fields = ["username", "password", "full_name", "phone", "region", "role"]
    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

class LandPlotSerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source="owner.full_name", read_only=True)
    class Meta:
        model = LandPlot
        fields = "__all__"
        read_only_fields = ["owner", "created_at", "cadastral_demo_number"]

class FarmSerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source="owner.full_name", read_only=True)
    class Meta:
        model = Farm
        fields = "__all__"
        read_only_fields = ["owner", "created_at"]

class NewsSerializer(serializers.ModelSerializer):
    class Meta:
        model = News
        fields = "__all__"

class RegistrationRequestSerializer(serializers.ModelSerializer):
    land_title = serializers.CharField(source="land.title", read_only=True)
    class Meta:
        model = RegistrationRequest
        fields = "__all__"
        read_only_fields = ["user", "status", "created_at"]
