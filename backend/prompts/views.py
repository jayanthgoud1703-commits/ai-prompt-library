from django.http import JsonResponse
from .models import Prompt
import json
from django.views.decorators.csrf import csrf_exempt
import redis

r = redis.Redis(host='localhost', port=6379, db=0)

@csrf_exempt
def prompt_list(request):
    if request.method == "GET":
        prompts = list(Prompt.objects.values())
        return JsonResponse(prompts, safe=False)

    if request.method == "POST":
        body = json.loads(request.body)

        if len(body.get('title', '')) < 3:
            return JsonResponse({"error": "Title too short"}, status=400)

        if len(body.get('content', '')) < 20:
            return JsonResponse({"error": "Content too short"}, status=400)

        if not (1 <= body.get('complexity', 0) <= 10):
            return JsonResponse({"error": "Invalid complexity"}, status=400)

        prompt = Prompt.objects.create(
            title=body['title'],
            content=body['content'],
            complexity=body['complexity']
        )

        return JsonResponse({"message": "Created", "id": prompt.id})

@csrf_exempt
def prompt_detail(request, id):
    try:
        prompt = Prompt.objects.get(id=id)
    except Prompt.DoesNotExist:
        return JsonResponse({"error": "Not found"}, status=404)

    key = f"prompt:{id}:views"
    view_count = r.incr(key)

    return JsonResponse({
        "id": prompt.id,
        "title": prompt.title,
        "content": prompt.content,
        "complexity": prompt.complexity,
        "view_count": view_count
    })