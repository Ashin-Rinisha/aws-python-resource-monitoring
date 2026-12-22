
import boto3
import csv
import os

s3 = boto3.client("s3")

def get_s3_buckets():

    response = s3.list_buckets()

    buckets = []

    for bucket in response["Buckets"]:

        buckets.append({
            "Bucket Name": bucket["Name"],
            "Creation Date": str(bucket["CreationDate"])
        })

    return buckets


def generate_s3_report():

    result = get_s3_buckets()

    os.makedirs("reports", exist_ok=True)

    with open("reports/s3_report.csv", "w", newline="") as file:

        fieldnames = ["Bucket Name", "Creation Date"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        writer.writerows(result)

    print("S3 report generated successfully!")

    if not result:
        print("No S3 buckets found in this AWS account.")
    else:
        for bucket in result:
            print(bucket)


if __name__ == "__main__":

    generate_s3_report()
