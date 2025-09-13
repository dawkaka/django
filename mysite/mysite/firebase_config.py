import os
import firebase_admin
from firebase_admin import credentials, firestore

class LazyFirestoreDB:
    _db = None

    def __getattr__(self, name):
        if self._db is None:
            if not firebase_admin._apps:
                SERVICE_ACCOUNT_KEY_PATH = os.path.join(os.path.dirname(__file__), '..', 'sk.json')
                cred = credentials.Certificate(SERVICE_ACCOUNT_KEY_PATH)
                firebase_admin.initialize_app(cred)
            self._db = firestore.client()
        return getattr(self._db, name)

db = LazyFirestoreDB()