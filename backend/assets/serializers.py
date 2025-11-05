from rest_framework import serializers
from .models import Region, User, Asset


class RegionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Region
        fields = ['id', 'name', 'created_at']
        read_only_fields = ['id', 'created_at']


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'name', 'email', 'created_at']
        read_only_fields = ['id', 'created_at']


class AssetSerializer(serializers.ModelSerializer):
    region_name = serializers.CharField(source='region.name', read_only=True)
    
    class Meta:
        model = Asset
        fields = ['id', 'name', 'serial_number', 'region', 'region_name', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
