from rest_framework import serializers
from .models import Transection

class TransectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transection
        fields = ['title', 'amount', 'transection_type']