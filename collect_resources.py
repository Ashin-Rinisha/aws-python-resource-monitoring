from ec2_monitor import get_ec2_instances

def analyze_resources():

    instances = get_ec2_instances()

    recommendations = []

    for instance in instances:

        state = instance["State"]

        instance_id = instance["Instance ID"]

        if state == "stopped":

            recommendations.append({
                "Resource": instance_id,
                "Issue": "EC2 instance is stopped",
                "Recommendation": "Review whether this instance is still required"
            })

        elif state == "running":

            recommendations.append({
                "Resource": instance_id,
                "Issue": "EC2 instance is running",
                "Recommendation": "Monitor CPU utilization and usage"
            })

    return recommendations


if __name__ == "__main__":

    results = analyze_resources()

    for item in results:
        print(item)

import pandas as pd
import os

from ec2_monitor import get_ec2_instances
from s3_monitor import get_s3_buckets

def generate_report():

    ec2_data = get_ec2_instances()

    s3_data = get_s3_buckets()

    os.makedirs("reports", exist_ok=True)

    ec2_df = pd.DataFrame(ec2_data)

    s3_df = pd.DataFrame(s3_data)

    ec2_df.to_csv(
        "reports/ec2_report.csv",
        index=False
    )

    s3_df.to_csv(
        "reports/s3_report.csv",
        index=False
    )

    print("AWS resource reports generated successfully!")


if __name__ == "__main__":
    generate_report()
