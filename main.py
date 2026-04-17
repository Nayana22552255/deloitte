# import the necessary modules and libraries
import json, unittest
from datetime import datetime, timezone

# use the open function to open read the three json files
with open('data-1.json', encoding='utf-8') as f:
    jsonData1 = json.load(f)
with open('data-2.json', encoding='utf-8') as f:
    jsonData2 = json.load(f)
with open('data-result.json', encoding='utf-8') as f:
    jsonExpectedResult = json.load(f)



def millis_to_iso(millis):
    return datetime.utcfromtimestamp(millis / 1000).isoformat() + "Z"
# convert json data from format 1 to the expected format


def convertFromFormat1(obj):
    locationParts = obj["location"].split("/")

    return {
        "deviceID": obj["deviceID"],
        "deviceType": obj["deviceType"],
        "timestamp": obj["timestamp"],  # already millis
        "location": {
            "country": locationParts[0],
            "city": locationParts[1],
            "area": locationParts[2],
            "factory": locationParts[3],
            "section": locationParts[4]
        },
        "data": {
            "status": obj["operationStatus"],
            "temperature": obj["temp"]
        }
    }
    

    

# convert json data from format 2 to the expected format
def convertFromFormat2(obj):
    # Convert ISO → millis (correct UTC handling)
    dt = datetime.strptime(obj["timestamp"], "%Y-%m-%dT%H:%M:%S.%fZ")
    dt = dt.replace(tzinfo=timezone.utc)   # 🔥 FIX HERE

    timestamp = int(dt.timestamp() * 1000)

    return {
        "deviceID": obj["device"]["id"],
        "deviceType": obj["device"]["type"],
        "timestamp": timestamp,
        "location": {
            "country": obj["country"],
            "city": obj["city"],
            "area": obj["area"],
            "factory": obj["factory"],
            "section": obj["section"]
        },
        "data": {
            "status": obj["data"]["status"],
            "temperature": obj["data"]["temperature"]
        }
    }
   


def main (jsonObject):

    result = {}

    if (jsonObject.get('device') == None):
        result = convertFromFormat1(jsonObject)
    else:
        result = convertFromFormat2(jsonObject)

    return result


# Test cases using unittest module
class TestSolution(unittest.TestCase):

    # Sanity test to ensure the expected result is as intended
    # converts json data to python objects usnig json.loads and json.dumps
    def test_sanity(self):

        result = json.loads(json.dumps(jsonExpectedResult))
        self.assertEqual(
            result,
            jsonExpectedResult
        )

    def test_dataType1(self):

        result = main (jsonData1)
        self.assertEqual(
            result,
            jsonExpectedResult,
            'Converting from Type 1 failed'
        )

    def test_dataType2(self):

        result = main (jsonData2)
        self.assertEqual(
            result,
            jsonExpectedResult,
            'Converting from Type 2 failed'
        )

if __name__ == '__main__':
    # run the tests
    unittest.main()