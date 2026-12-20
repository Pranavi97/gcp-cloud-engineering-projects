from flask import Flask, jsonify
import csv
import os
app = Flask(__name__)

def load_billing_data():
    billing_data=[]
    with open("sample_gcp_billing_data.csv","r") as file:
        for row in csv.DictReader(file):
            row["cost"]=float(row["cost"])
            billing_data.append(row)
    return billing_data
            
billing_data = load_billing_data()

@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({
        "status": "healthy",
        "message": "cloud cost API is running"})

@app.route("/cost/summary", methods=["GET"])
def cost_summary():
    total_cost = sum(record["cost"] for record in billing_data)
    return jsonify({
        "total_expenditure": round(total_cost,2),
        "currency": "USD",
        "number_of_records": len(billing_data)
    })


def calculate_by_service():
    service_cost={}
    for record in billing_data:
        service=record["service"]
        cost=record["cost"]

        if service in service_cost:
            service_cost[service]+=cost
        else:
            service_cost[service]=cost
            
    return service_cost

@app.route("/cost/services", methods=["GET"])
def cost_by_service():
    service_cost = calculate_by_service()
    return jsonify({
            "service_wise_cost": service_cost
        })  

@app.route("/cost/projects", methods=["GET"])
def cost_by_project():
    project_cost={}
    for record in billing_data:
        project_id=record["project_id"]
        cost=record["cost"]

        if project_id in project_cost:
            project_cost[project_id]+=cost
        else:
            project_cost[project_id]=cost
            
    return jsonify({
        "project_wise_cost": project_cost
    }) 
 
@app.route("/cost/top-services", methods=["GET"])
def top_services():
    service_cost=calculate_by_service()
    top_three_values=sorted(service_cost.items(), key=lambda x: x[1], reverse=True)[:3]
    return jsonify({
            "top_three_services": top_three_values
        }) 

@app.route("/cost/daily_cost", methods=["GET"])
def daily_cost():
    daily_cost={}
    for record in billing_data:
        date=record["usage_date"]
        cost=record["cost"]
        if date in daily_cost:
            daily_cost[date]+=cost
        else:
            daily_cost[date]=cost
    average_daily_cost=sum(daily_cost.values())/len(daily_cost)
    highest_daily_cost=max(daily_cost.values())
    highest_spending_day = max(daily_cost, key=daily_cost.get)
    lowest_daily_cost=min(daily_cost.values())
    lowest_spending_day=min(daily_cost,key=daily_cost.get )

        
    return jsonify({
        "daily_wise_cost": daily_cost,
        "average_daily_cost": round(average_daily_cost,2),
        "highest_spending_day": highest_spending_day,
        "highest_spending_cost": highest_daily_cost,
        "lowest_spending_day": lowest_spending_day,
        "lowest_spending_cost": lowest_daily_cost
    })

def calculate_daily_cost_by_service():
    service_daily_cost={}
    for records in billing_data:
        service=records["service"]
        usage_date=records["usage_date"]
        cost=records["cost"]
        if service in service_daily_cost:
            if usage_date in service_daily_cost[service]:
                service_daily_cost[service][usage_date]+=cost
            else:
                service_daily_cost[service][usage_date]=cost
        else:
            service_daily_cost[service]={}
            service_daily_cost[service][usage_date]=cost
        
        
    return service_daily_cost

@app.route("/cost/anomalies", methods=["GET"])
def anomaly_detection():
    service_daily_cost=calculate_daily_cost_by_service()
    average_cost_by_service={}
    threshold_by_service={}
    anomalies=[]
    for service in service_daily_cost:
            daily_cost=service_daily_cost[service]
            length_of_service=len(daily_cost)
            average_cost_by_service[service]=round(sum(daily_cost.values())/length_of_service,2)
            threshold_by_service[service]=round(average_cost_by_service[service]*1.5,2)
            for usage_date, cost in daily_cost.items():
                if cost > threshold_by_service[service]:
                    anomalies.append({
                        "service":service,
                        "date": usage_date,
                        "actual_cost": round(cost,2),
                        "threshold": threshold_by_service[service]
                    })
    return jsonify({
    "average_cost_by_service": average_cost_by_service,
    "threshold_by_service": threshold_by_service,
    "anomalies": anomalies
})

    


if __name__=="__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)