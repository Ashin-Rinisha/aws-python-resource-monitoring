import boto3
from datetime import date, timedelta

# Cost Explorer uses this service endpoint region
ce = boto3.client(
    "ce",
    region_name="us-east-1"
)

def get_aws_cost():

    end_date = date.today()

    start_date = (
        end_date.replace(day=1) - timedelta(days=1)
    ).replace(day=1)

    response = ce.get_cost_and_usage(
        TimePeriod={
            "Start": start_date.isoformat(),
            "End": end_date.isoformat()
        },
        Granularity="MONTHLY",
        Metrics=["UnblendedCost"]
    )

    results = []

    for item in response["ResultsByTime"]:

        amount = float(
            item["Total"]["UnblendedCost"]["Amount"]
        )

        unit = item["Total"]["UnblendedCost"]["Unit"]

        results.append({
            "Start": item["TimePeriod"]["Start"],
            "End": item["TimePeriod"]["End"],
            "Cost": amount,
            "Currency": unit
        })

    return results


if __name__ == "__main__":

    for item in get_aws_cost():
        print(item)
