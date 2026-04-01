import json

json_data='{"name":"venugopal","age":"21","address":null}'
python_data=json.loads(json_data)
print(python_data)

import requests
get='http://127.0.0.1:8000/api/getemployeeapi/'
res=requests.get(get)
print(res.json())
