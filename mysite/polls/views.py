
from django.http import HttpResponse, JsonResponse
from .models import Question
import logging
import json
import urllib.request
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings

logger = logging.getLogger(__name__)

def index(request):
    logger.info("Request for questions")
    latest_question_list = Question.objects.order_by('-pub_date')[:5]
    output = ", ".join([q.question_text for q in latest_question_list])

    if settings.FIRESTORE_DB:
        try:
            doc_ref = settings.FIRESTORE_DB.collection('polls').document('questions')
            doc_ref.set({
                'latest_questions': [q.question_text for q in latest_question_list]
            })
            logger.info("Successfully wrote to Firestore")
        except Exception as e:
            logger.error(f"Failed to write to Firestore: {e}")

    return HttpResponse(output)

@csrf_exempt
def placeholder_request(request):
    if request.method == 'POST':
        return JsonResponse({"hello": "world"})
    return JsonResponse({'error': 'Invalid request method'}, status=405)

from django.contrib.auth.decorators import login_required

@login_required
def profile(request):
    return JsonResponse({"username": request.user.username})

from django.shortcuts import render

@csrf_exempt
def create_post(request):
    if request.method == 'POST':
        if settings.FIRESTORE_DB:
            try:
                data = json.loads(request.body)
                doc_ref = settings.FIRESTORE_DB.collection('posts').document()
                author = request.user.username if request.user.is_authenticated else 'Anonymous'
                doc_ref.set({
                    'title': data['title'],
                    'body': data['body'],
                    'author': author
                })
                return JsonResponse({'success': True})
            except Exception as e:
                return JsonResponse({'success': False, 'error': str(e)})
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

def list_posts(request):
    if settings.FIRESTORE_DB:
        try:
            posts_ref = settings.FIRESTORE_DB.collection('posts').stream()
            posts = [post.to_dict() for post in posts_ref]
            return JsonResponse({'posts': posts})
        except Exception as e:
            return JsonResponse({'error': str(e)})
    return JsonResponse({'error': 'Firestore not configured'})
