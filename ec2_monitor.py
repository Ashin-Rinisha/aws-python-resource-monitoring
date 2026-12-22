
import boto3

# Connect to AWS EC2
ec2 = boto3.client("ec2", region_name="ap-southeast-2")

def get_ec2_instances():

    response = ec2.describe_instances()

    instances = []

    for reservation in response["Reservations"]:

        for instance in reservation["Instances"]:

            instance_id = instance["InstanceId"]

            state = instance["State"]["Name"]

            instance_type = instance["InstanceType"]

            instances.append({
                "Instance ID": instance_id,
                "Instance Type": instance_type,
                "State": state
            })

    return instances


if __name__ == "__main__":

    result = get_ec2_instances()

    for instance in result:
        print(instance)

def get_cpu_utilization(instance_id):

    cloudwatch = boto3.client(
        "cloudwatch",
        region_name="ap-southeast-2"
    )

    from datetime import datetime, timedelta, timezone

    end_time = datetime.now(timezone.utc)
    start_time = end_time - timedelta(hours=24)

    response = cloudwatch.get_metric_statistics(
        Namespace="AWS/EC2",
        MetricName="CPUUtilization",
        Dimensions=[
            {
                "Name": "InstanceId",
                "Value": instance_id
            }
        ],
        StartTime=start_time,
        EndTime=end_time,
        Period=3600,
        Statistics=["Average"]
    )

    datapoints = response["Datapoints"]

    if not datapoints:
        return None

    average_cpu = sum(
        point["Average"] for point in datapoints
    ) / len(datapoints)

    return round(average_cpu, 2)
cpu = get_cpu_utilization("i-0caf8f4ac87c38e4c")

print("Average CPU:", cpu)