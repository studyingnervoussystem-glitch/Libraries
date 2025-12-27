'''import json
import requests
import sys

if len(sys.argv) != 2:
    sys.exit()

response = requests.get("https://itunes.apple.com/search?entity=song&limit=1&term=weezer" + sys.argv[1])
print(json.dumps(response.json(), indent = 2))'''
#5:59 done cause term = leave there, nothing should be there
'''import json

import requests
import sys
if len(sys.argv) != 2:
    sys.exit()

response = requests.get("https://itunes.apple.com/search?entity=song&limit=50&term=" + sys.argv[1])
o = response.json()

for result in o["results"]:
    print(result["trackName"])'''

#pypi = we can write our own code and others can use them online
import json

import requests
import sys
if len(sys.argv) !=2:
    sys.exit()
response = requests.get("https://itunes.apple.com/search?entity=song&limit=50&term=trackName" + sys.argv[1])
o = response.json()
for result in o["results"]:
    print(result["trackName"])