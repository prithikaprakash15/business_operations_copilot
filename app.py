
import streamlit as st
import pandas as pd
from datetime import date

from database import create_table, add_task, get_tasks

from ai_assistant import (
    generate_task_description,
    generate_business_insights,
    answer_business_question
)

from data_analyzer import (
    load_business_data,
    analyze_business_data,
    calculate_sales_metrics
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Business Operations Copilot",
    page_icon="📊",
    layout="wide"
)

create_table()

st.title("Business Operations Copilot")

st.caption(
    "An AI-powered platform to manage tasks, "
    "analyse sales, and support business decisions."
)


# ==========================================
# AI TASK ASSISTANT
# ==========================================

st.divider()
st.header("🤖 AI Task Assistant")

ai_task_title = st.text_input(
    "Enter Task Name",
    key="ai_task_title"
)

if st.button("Generate Task with AI"):

    if ai_task_title.strip():

        with st.spinner("AI is generating your task..."):

            try:
                ai_result = generate_task_description(
                    ai_task_title
                )

                st.session_state["ai_result"] = ai_result

            except Exception as e:
                st.error(f"AI Error: {e}")

    else:
        st.warning("Please enter a task name.")

if "ai_result" in st.session_state:
    st.subheader("AI Generated Task")
    st.markdown(st.session_state["ai_result"])


# ==========================================
# CREATE A NEW TASK
# ==========================================

st.divider()
st.header("Create a New Task")

with st.form("task_form"):

    title = st.text_input("Task Name")
    owner = st.text_input("Assigned To")

    priority = st.selectbox(
        "Priority",
        ["High", "Medium", "Low"]
    )

    due_date = st.date_input(
        "Deadline",
        value=date.today()
    )

    status = st.selectbox(
        "Status",
        ["Not Started", "In Progress", "Completed", "Blocked"]
    )

    submitted = st.form_submit_button("Add Task")

    if submitted:

        if title.strip() and owner.strip():

            add_task(
                title.strip(),
                owner.strip(),
                priority,
                due_date.isoformat(),
                status
            )

            st.success("Task added successfully!")
            st.rerun()

        else:
            st.error("Please enter both the task name and owner.")


# ==========================================
# PROJECT TASK TRACKER
# ==========================================

st.divider()
st.header("Project Task Tracker")

tasks = get_tasks()

columns = [
    "ID",
    "Task",
    "Owner",
    "Priority",
    "Deadline",
    "Status"
]

df = pd.DataFrame(tasks, columns=columns)

if not df.empty:

    today = date.today().isoformat()

    completed = (
        df["Status"] == "Completed"
    ).sum()

    total = len(df)

    overdue = (
        (df["Deadline"] < today) &
        (df["Status"] != "Completed")
    ).sum()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Tasks", total)
    col2.metric("Completed Tasks", int(completed))
    col3.metric("Overdue Tasks", int(overdue))

    st.subheader("Task Details")
    st.dataframe(df, use_container_width=True)

    st.subheader("Task Status Overview")
    st.bar_chart(df["Status"].value_counts())

else:

    st.info("No tasks yet. Create your first task above.")


# ==========================================
# BUSINESS DATA ANALYSIS
# ==========================================

st.divider()
st.header("📊 Business Data Analysis")

st.write(
    "Upload your business sales dataset "
    "in CSV or Excel format."
)

uploaded_file = st.file_uploader(
    "Upload Business Data",
    type=["csv", "xlsx"],
    key="business_data_upload"
)

if uploaded_file is not None:

    try:

        business_df = load_business_data(uploaded_file)

        st.subheader("Uploaded Dataset")

        st.dataframe(
            business_df,
            use_container_width=True
        )

        # DATASET OVERVIEW

        st.divider()
        st.subheader("Dataset Overview")

        summary = analyze_business_data(business_df)

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Records", summary["total_rows"])
        col2.metric("Total Columns", summary["total_columns"])
        col3.metric("Missing Values", summary["missing_values"])
        col4.metric("Duplicate Rows", summary["duplicate_rows"])

        # SALES PERFORMANCE

        st.divider()
        st.subheader("💰 Sales Performance Dashboard")

        sales_data, metrics = calculate_sales_metrics(
            business_df
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Revenue",
            f"₹{metrics['total_revenue']:,.2f}"
        )

        col2.metric(
            "Total Quantity Sold",
            f"{metrics['total_quantity']:,.0f}"
        )

        col3.metric(
            "Average Revenue per Record",
            f"₹{metrics['average_revenue']:,.2f}"
        )

        st.subheader("Calculated Sales Data")

        st.dataframe(
            sales_data,
            use_container_width=True
        )
        st.subheader("Detailed Product Performance")

        st.dataframe(
            metrics["product_analysis"],
            use_container_width=True
        )

        # REVENUE CHARTS

        st.divider()
        st.subheader("Revenue by Product")
        st.bar_chart(metrics["product_revenue"])

        st.subheader("Revenue by Region")
        st.bar_chart(metrics["region_revenue"])

        st.subheader("Revenue by Category")
        st.bar_chart(metrics["category_revenue"])

        # AI BUSINESS ANALYST

        st.divider()
        st.header("🤖 AI Business Analyst")

        if st.button("Generate AI Business Insights"):

            with st.spinner("AI is analysing your business data..."):

                try:

                    insights = generate_business_insights(metrics)

                    st.session_state["business_insights"] = insights

                except Exception as e:

                    st.error(f"AI Analysis Error: {e}")

        if "business_insights" in st.session_state:

            st.subheader("AI-Generated Business Report")

            st.markdown(
                st.session_state["business_insights"]
            )

        # ==================================
        # AI CHAT WITH BUSINESS DATA
        # ==================================

        st.divider()

        st.header("💬 Chat with Your Business Data")

        st.write(
            "Ask questions about your uploaded sales data "
            "and get answers from your AI assistant."
        )

        # Initialise chat history

        if "business_chat_history" not in st.session_state:
            st.session_state["business_chat_history"] = []

        # Clear chat button

        if st.button("Clear Chat History"):

            st.session_state["business_chat_history"] = []
            st.rerun()

        # Display previous messages

        for message in st.session_state["business_chat_history"]:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])

        # User question input

        user_question = st.chat_input(
            "Ask a question about your business data..."
        )

        if user_question:

            # Display user question

            st.session_state["business_chat_history"].append(
                {
                    "role": "user",
                    "content": user_question
                }
            )

            with st.chat_message("user"):
                st.markdown(user_question)

            # Generate AI answer

            with st.chat_message("assistant"):

                with st.spinner("AI is analysing your question..."):

                    try:

                        answer = answer_business_question(
                            user_question,
                            metrics,
                            sales_data
                        )

                        st.markdown(answer)

                        st.session_state["business_chat_history"].append(
                            {
                                "role": "assistant",
                                "content": answer
                            }
                        )

                    except Exception as e:

                        st.error(f"AI Chat Error: {e}")

    except Exception as e:

        st.error(f"Unable to process file: {e}")
