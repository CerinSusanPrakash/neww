from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import numpy
import pickle
import json
with open("data.pkl",'rb') as f:
    model=pickle.load(f)

# Create your views here.
@csrf_exempt

def predict(request):
    if request.method=='POST':
        data=json.loads(request.body)
        print(data)
        input_data=numpy.array([
            int(data['name']),int(data['email']),int(data['phone']),int(data['address']),int(data['city'])
        ]).reshape(1,-1)
        prediction = model.predict(input_data)[0]

        # response = {
        #     'prediction': int(prediction),
        #     'message': "High Risk: The model predicts a potential heart disease." if prediction == 1 else "Low Risk: The model predicts a healthy heart condition."
        # }
        return JsonResponse({"pred":int(prediction)})
    return JsonResponse({"message":"hello"})

