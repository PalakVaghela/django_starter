from django.shortcuts import render

# Create your views here.
def all_test(req):
    return render(req, 'test_app/all_test.html')
