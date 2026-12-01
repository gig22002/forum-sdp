""" Program to convert JSON to PUG format """
import sys
import json

def ProcessJSON(_json):
    with open("./connecticut.cells", "w") as f:
        f.write("civic\n\tconnecticut")
        print(_json[0])

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Error: must include JSON filepath")
    path = sys.argv[1]

    #parse json
    with open(path, "r") as f:
        data = json.load(f)

    #pass data to processor
    ProcessJSON(data)
