from django.shortcuts import render
from .models import testFirstModel

# Create your views here.
def all_test(req):
    data_of_model = testFirstModel.objects.all
    return render(req, 'test_app/all_test.html', {'data_of_model': data_of_model})
# here test_app is folder name in which we have html file. so whe have to give (req., template/view to show, databse)
# That's how we can pass data of the models to the views
