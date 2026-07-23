import sys
import json

values_file = sys.argv[1]
tests_file = sys.argv[2]
report_file = sys.argv[3]

with open(values_file, "r") as file:
    values_data = json.load(file)

with open(tests_file, "r") as file:
    tests_data = json.load(file)

values_dict = {}

for item in values_data["values"]:
    values_dict[item["id"]] = item["value"]

def fill_values(tests):
    for test in tests:
        if test["id"] in values_dict:
            test["value"] = values_dict[test["id"]]
        if "values" in test:
            fill_values(test["values"])

fill_values(tests_data["tests"])

with open(report_file, "w") as file:
    json.dump(tests_data, file, indent=2)