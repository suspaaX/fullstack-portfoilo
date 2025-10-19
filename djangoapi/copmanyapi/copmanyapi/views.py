from django.http import  JsonResponse


def Home_page(request):

    Friends = [
        'ankit','ravi','subham'
    ]

    return JsonResponse(Friends, safe=False)