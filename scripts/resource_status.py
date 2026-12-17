import json
from office.resource_guard import snapshot
if __name__ == '__main__':
    print(json.dumps(snapshot(),indent=2))
