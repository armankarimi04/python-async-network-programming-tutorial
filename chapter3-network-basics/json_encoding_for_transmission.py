# Data must be encoded to a suitable format before transmission can begin

import json

data = {'name': "Alice", 'age': 30, 'city': "New York"}
json_data = json.dumps(data)

print(json_data)

