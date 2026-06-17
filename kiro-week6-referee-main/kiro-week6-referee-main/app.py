import streamlit as st

# Page config
st.set_page_config(
    page_title="AWS EC2 vs Lambda Decision Assistant",
    layout="wide"
)

st.title("AWS EC2 vs Lambda Decision Assistant")

# Sidebar Inputs
st.sidebar.header("Input")

application_type = st.sidebar.selectbox(
    "Application Type",
    ["Event-driven", "Long-running", "Batch Processing"]
)

usage_pattern = st.sidebar.selectbox(
    "Usage Pattern",
    ["Rare Usage", "Frequent Usage", "Continuous Usage"]
)

execution_time = st.sidebar.selectbox(
    "Execution Time",
    ["Short Duration", "Medium Duration", "Long Duration"]
)

need_control = st.sidebar.selectbox(
    "Environment Control Needed?",
    ["Low", "Medium", "High"]
)

# Decision Logic
lambda_score = 0
ec2_score = 0

if application_type == "Event-driven":
    lambda_score += 2
else:
    ec2_score += 2

if usage_pattern == "Rare Usage":
    lambda_score += 2
elif usage_pattern == "Continuous Usage":
    ec2_score += 2

if execution_time == "Short Duration":
    lambda_score += 2
else:
    ec2_score += 2

if need_control == "High":
    ec2_score += 2
else:
    lambda_score += 1

# Results Section
st.subheader("Results")

if lambda_score > ec2_score:
    st.success("Recommended: AWS Lambda")
    confidence = int((lambda_score / (lambda_score + ec2_score)) * 100)
    cost = "Low Cost Estimate"

    pros = [
        "Quick Scalability",
        "Serverless",
        "No Server Management"
    ]

    cons = [
        "Limited Execution Time",
        "Less Environment Control"
    ]
else:
    st.success("Recommended: AWS EC2")
    confidence = int((ec2_score / (lambda_score + ec2_score)) * 100)
    cost = "Moderate to High Cost"

    pros = [
        "Full Control Over Environment",
        "Supports Long-Running Workloads",
        "Custom Configurations"
    ]

    cons = [
        "Manual Scaling",
        "Server Maintenance Required"
    ]

st.write(f"**Confidence:** {confidence}%")
st.write(f"**Cost:** {cost}")

st.markdown("### Pros & Cons")

st.markdown("**Pros:**")
for p in pros:
    st.write(f"- {p}")

st.markdown("**Cons:**")
for c in cons:
    st.write(f"- {c}")

# Trade-off Explanation
st.markdown("---")
st.header("Decision Trade-Offs")

st.subheader("When to Use EC2")
st.write("- Full Control Over Environment")
st.write("- Long-Running, Stable Workloads")

st.subheader("When to Use Lambda")
st.write("- Event-Driven, Intermittent Tasks")
st.write("- Auto-Scaling Needs")

st.subheader("Key Trade-offs")
st.write("- Cost vs Scalability")
st.write("- Control vs Simplicity")
st.write("- Flexibility vs Maintenance")
