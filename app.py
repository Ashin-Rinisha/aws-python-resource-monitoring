import streamlit as st
import pandas as pd
import plotly.express as px

from ec2_monitor import get_ec2_instances
from s3_monitor import get_s3_buckets
from cost_monitor import get_aws_cost

st.set_page_config(
    page_title="AWS Cost Optimizer",
    page_icon="☁️",
    layout="wide"
)

st.title("AWS Resource Monitoring Dashboard")

st.write(
    "Monitor EC2, S3 and AWS cloud costs."
)

if st.button("Refresh AWS Data"):

    try:
        ec2 = get_ec2_instances()
        s3 = get_s3_buckets()
        costs = get_aws_cost()

        st.session_state["ec2"] = ec2
        st.session_state["s3"] = s3
        st.session_state["costs"] = costs

        st.success("AWS data retrieved successfully!")

    except Exception as e:
        st.error(f"Error connecting to AWS: {e}")


if "ec2" in st.session_state:

    ec2_df = pd.DataFrame(st.session_state["ec2"])

    s3_df = pd.DataFrame(st.session_state["s3"])

    cost_df = pd.DataFrame(st.session_state["costs"])

    running = sum(
        1 for x in st.session_state["ec2"]
        if x["State"] == "running"
    )

    stopped = sum(
        1 for x in st.session_state["ec2"]
        if x["State"] == "stopped"
    )

    bucket_count = len(s3_df)

    col1, col2, col3 = st.columns(3)

    col1.metric("Running EC2", running)

    col2.metric("Stopped EC2", stopped)

    col3.metric("S3 Buckets", bucket_count)

    st.subheader("EC2 Instance Details")

    st.dataframe(ec2_df, use_container_width=True)

    st.subheader("S3 Bucket Details")

    st.dataframe(s3_df, use_container_width=True)

    st.subheader("AWS Cost Information")

    if not cost_df.empty:

        st.dataframe(cost_df, use_container_width=True)

        fig = px.bar(
            cost_df,
            x="Start",
            y="Cost",
            color="Currency",
            title="AWS Monthly Cost"
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("No cost information available.")

else:
    st.info("Click Refresh AWS Data to start monitoring.")
