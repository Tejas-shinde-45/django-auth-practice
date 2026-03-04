import requests
import json

URL=""

def get_data(pk=None):
    data={}
    if pk is not None:
        data={'id':pk}
    json_data=json.dumps(data)
    r=requests.get(url=URL,data=json_data)
    data=r.json()
    print(data)

get_data(1)