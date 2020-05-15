import re

line = "The ghost that says boo haunts the loo."
matches = re.findall(".oo", line)
print(matches)
