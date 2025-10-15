from rest_framework import serializers
from .models import person, color
from django.contrib.auth.models import User

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'password', 'email']

    def validate (self, data):
        if User.objects.filter(username=data['username']).exists():
            raise serializers.ValidationError("Username already exists")
        if User.objects.filter(email=data['email']).exists():
            raise serializers.ValidationError("Email already exists")
        return data

class ColorSerializer(serializers.ModelSerializer):
    class Meta:
        model = color
        fields = '__all__'

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()
    email = serializers.EmailField(required=False)




    
class PersonSerializer(serializers.ModelSerializer):
    color_name = serializers.CharField(source='color.color_name', read_only=True)
    country = serializers.CharField(default='USA', read_only=True)
    class Meta:
        model = person
        fields = '__all__'

    def validate_name(self, value):
        if not value.isalpha():
            raise serializers.ValidationError(
                "Name must contain only alphabetic characters.")
        special_characters = "!@#$%^&*()-+?_=,<>/"
        if any(char in special_characters for char in value):
            raise serializers.ValidationError(
                "Name must not contain special characters.")
        return value

    def validate_age(self, value):
        if value < 18:
            raise serializers.ValidationError(
                "Age must be 18 or older.")
        return value

    def get_country(self):
        return "USA"
    

