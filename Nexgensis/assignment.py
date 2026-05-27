import math
import json

# 1. Read and parse the JSON file manually
with open("data.json","r") as file:
    data=json.load(file)
    warehouses=data["warehouses"]
    agents=data["agents"]
    packages=data["packages"]

# 2. Distance function
def distance(point1,point2):
    return math.sqrt((point1[0]-point2[0])**2 + (point1[1]-point2[1])**2)

# 3. create Report
report ={}
for agent in agents:
    report[agent]={"package_delivered":0,
                   "total_distance":0}

# 4. Asign package
for package in packages:
    warehouse_name=package['warehouse']
    warehouse_location=warehouses[warehouse_name]
    destination=package['destination']

nearest_agent=None
minimum_distance=float("inf")

# find nearest agent to warehouse
for agent,agent_location in agents.items():
    d=distance(agent_location,warehouse_location)

    if d<minimum_distance:
        minimum_distance=d
        nearest_agent=agent
    
# Delivery distance
warehouse_distance=distance(warehouse_location,destination)

total_trip=minimum_distance+warehouse_distance

# update report
report[nearest_agent]["package_delivered"]+=1
report[nearest_agent]["total_distance"]+=round(total_trip,2)


# 5. calculate efficiency
    # efficiency=total_distance/package

best_agent=None
best_efficiency=float("inf")

for agent in report:
    delivered=report[agent]["package_delivered"]
    total_distance=report[agent]["total_distance"]
    
    if delivered>0:
        efficiency=round(total_distance/delivered,2)
    else:
        efficiency=0
        
    report[agent]['efficiency']=efficiency

    if delivered > 0 and efficiency < best_efficiency:
        best_efficiency=efficiency
        best_agent=agent

# add best agent
report["best_agent"]=best_agent

# save report
with open("report.json","w") as file:
    json.dump(report,file,indent=4)

# print report 
print(json.dumps(report,indent=4))