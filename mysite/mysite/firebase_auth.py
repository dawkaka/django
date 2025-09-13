
import firebase_admin.auth
from django.contrib.auth.backends import BaseBackend
from django.contrib.auth.models import User

class FirebaseAuthenticationBackend(BaseBackend):
    def authenticate(self, request, token=None):
        try:
            decoded_token = firebase_admin.auth.verify_id_token(token)
            uid = decoded_token['uid']
            try:
                user = User.objects.get(username=uid)
            except User.DoesNotExist:
                user = User.objects.create_user(username=uid)
            return user
        except Exception as e:
            return None

    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None
