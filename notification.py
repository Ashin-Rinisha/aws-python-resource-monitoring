import boto3

sns = boto3.client(
    "sns",
    region_name="ap-southeast-2"
)

TOPIC_ARN = "arn:aws:sns:ap-southeast-2:291667884932:Resource-Monitor-Alerts"

def send_alert(message):

    response = sns.publish(
        TopicArn=TOPIC_ARN,
        Subject="AWS Resource Monitoring Alert",
        Message=message
    )

    print("Notification sent successfully!")
    return response


if __name__ == "__main__":

    send_alert(
        "Warning: EC2 resource monitoring alert. "
        "Please review your AWS resources."
    )
