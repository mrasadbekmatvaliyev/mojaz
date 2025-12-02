import json
from django.http import JsonResponse, HttpResponseNotAllowed
from .models import Product

def products(request):
    if request.method == "GET":
        items = Product.objects.all()
        data = [
            {
                "id": p.id,
                "name": p.name,
                "price": p.price,
                "image_url": p.image_url,
                "description": p.description
            }
            for p in items
        ]
        return JsonResponse(data, safe=False)

    if request.method == "POST":
        body = json.loads(request.body.decode("utf-8"))
        p = Product.objects.create(
            name=body["name"],
            price=body["price"],
            image_url=body["image_url"],
            description=body.get("description", "")  # description optional
        )
        return JsonResponse(
            {
                "id": p.id,
                "name": p.name,
                "price": p.price,
                "image_url": p.image_url,
                "description": p.description
            },
            status=201
        )

    return HttpResponseNotAllowed(["GET", "POST"])
