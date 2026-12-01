""" Program to convert JSON to PUG format """
import sys
import json

def CreateTownMapping(path="./townmap.csv"):
    """ Currently hardcoded to CT """
    mapping = dict()
    with open(path, "r") as f:
        for l in f:
            data = l.strip().split(",")
            mapping[data[0]] = data[1]

    return mapping

def MapItemsToCounties(_json, _map):
    counties = {
                "Fairfield":[],
                "Hartford":[],
                "Litchfield":[],
                "Middlesex":[],
                "New Haven":[],
                "New London":[],
                "Tolland":[],
                "Windham":[],
                "Misc":[]
            }

    for item in _json:
        #get town from each json element
        town = item["Municipality or Borough"]
        #get the corresponding county for that town
        try:
            county = _map[town]
        except:
            #logic for error handling
            failed = True
            #try each word for edge cases except boroughs (e.g. "City of Groton")
            if "Borough" not in town:
                for word in town.split(" "):
                    try:
                        county = _map[word]
                        failed = False
                        break
                    except:
                        pass
            if failed:
                county = "Misc"

        #map item to county
        counties[county].append(item)

    return counties

def DataToPUGLine(header, _id, element):
    """ Turn JSON block into a PUG oneliner """
    l = f"({header} id=\"{_id}\" " #initialize with params
    for x in element.keys(): #enumerate elements
        l += f"{x.lower()}=\"{element[x]}\" "

    return l+"status=\"sample\")" #finish formatting (replace extra space with paranthesis"

def ProcessJSON(_json, _map):
    with open("./connecticut.cells", "w") as f:
        f.write("civic\n\tconnecticut\n") #write header
        for k in _map.keys():
            f.write("\t\t"+k.lower()+"\n") #write county
            townI = 1 #town index
            for item in _map[k]:
                #town parsing
                town = item["Municipality or Borough"] #get town name
                f.write("\t\t\t"+town.lower()+"\n") #write town
                #construct town tag
                townTag = f"(municipality place id=\"ct-{k.lower()}-municipality-{townI}\" name=\"{town}\" population=\"12345\" status=\"sample\""
                f.write("\t\t\t\t"+townTag+"\n")
                
                #officials parsing
                f.write("\t\t\t\tofficials\n") #write officials header
                ofI = 1 #official index
                for off in item["Officials"]:
                    f.write("\t\t\t\t\t"+DataToPUGLine("official", f"ct-{k.lower()}-{town.lower()}-official-{ofI}", off)+"\n")
                    ofI += 1

                #district parsing (sample)
                f.write("\t\t\t\tdistricts\n") #write districts header
                distTag = f"(district id=\"ct-{k.lower()}-{town.lower()}-district-1\" name=\"sample-district\" title=\"Sample Council District\" status=\"sample\")"
                f.write("\t\t\t\t\t"+distTag+"\n")

                #election parsing (sample)
                f.write("\t\t\t\telections\n") #write electrons header
                elecTag = f"(election id=\"ct-{k.lower()}-{town.lower()}-election-1\" name=\"sample-election\" title=\"Sample Election District\" status=\"sample\")"
                f.write("\t\t\t\t\t"+elecTag+"\n")

                townI += 1

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Error: must include JSON filepath")
    path = sys.argv[1]

    #parse json
    with open(path, "r") as f:
        data = json.load(f)

    #create town mapping
    _map = CreateTownMapping()
    #map json elements to counties
    counties = MapItemsToCounties(data, _map)

    #pass data to processor
    ProcessJSON(data, counties)
