from fastapi import FastAPI
from fastapi import Path #To enhance readability of path parameters and a bit of data validation is also done
from fastapi import HTTPException #To return custom HTTP error responses when something goes wrong in API
from fastapi import Query
import json

app = FastAPI()

#To access data from json file
#Its better to create a fn and then call it to get patients data instead of repeating this code again and again
def load_data():
    with open('patients.json', 'r') as f:
        data = json.load(f)
    return data    

@app.get('/')
def home():
    return {'message' : 'Welcome to the Website'}

@app.get('/about')
def about():
    return {'message' : 'You can Create patient record, read it, update it, delete it'}

#To fetch data of all patients
@app.get('/view')
def view():
    data = load_data()
    return data

#To fetch info of specific patient
#The code also contains use of Path()
@app.get('/patient/{patient_id}')
def view_patient(patient_id : str = Path(..., description='This path param takes to specific patient', example='P001')): 
    #Path() is used in the parameter section of fn for a endpoint
    #... tell that this path param is reqd(normally all path params are reqd)
    data = load_data()

    if patient_id in data:
        return data[patient_id]
    
    #if data not found we'll raise httpexception
    return HTTPException(status_code=404, detail='Data Not Found')

#Use of Query Parameters
@app.get('/sort')
def sort_patients(sort_by: str = Query(..., description='View the patients in sorted order of their height, weight or bmi'), order : str = Query('asc', description='sort in ascending or descending order')):
    #order is optional so we didn't use ...
    valid_fields = ['height', 'weight', 'bmi']

    if sort_by not in valid_fields:
        return HTTPException(status_code=400, detail=f'Invalid Field.Select a valid field from {valid_fields}')
    
    if order not in ['asc', 'desc']:
        return HTTPException(status_code=400, detail='Select either asc or desc')
    
    data = load_data();
    sorted_order = True if order=='desc' else False

    #don't worry below fn is used to sort dict and you can get it from gpt
    sorted_data = sorted(data.values(), key=lambda x : x.get(sort_by, 0), reverse = sorted_order)
    return sorted_data

#Creating a new patient
