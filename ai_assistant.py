
import ollama


def generate_task_description(task_title):

    prompt = f"""
    You are an intelligent business operations assistant.

    Create a professional task description for:

    Task: {task_title}

    Suggest a priority: High, Medium, or Low.

    Return:

    Description:
    Priority:
    """

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


def generate_business_insights(metrics):

    product_analysis = metrics["product_analysis"].to_string()

    prompt = f"""
    You are a professional Business Intelligence Analyst.

    Analyse these verified business sales calculations.

    Total Revenue: ₹{metrics['total_revenue']:,.2f}

    Total Quantity Sold: {metrics['total_quantity']}

    Average Revenue per Record:
    ₹{metrics['average_revenue']:,.2f}

    VERIFIED PRODUCT ANALYSIS:
    {product_analysis}

    REVENUE BY REGION:
    {metrics['region_revenue'].to_string()}

    REVENUE BY CATEGORY:
    {metrics['category_revenue'].to_string()}

    Instructions:

    1. Use the verified calculations provided.
    2. Never change or invent numerical values.
    3. Identify the highest revenue product.
    4. Identify the highest quantity product.
    5. Identify the best-performing region.
    6. Explain important business observations.
    7. Suggest three practical improvements.
    8. Do not assume that high revenue means high demand.
    9. Do not claim reasons that are not supported by data.

    Use simple professional English.
    """

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


def answer_business_question(question, metrics, sales_data):

    product_analysis = metrics["product_analysis"].to_string()

    prompt = f"""
    You are a professional AI Business Data Analyst.

    Answer the user's question using the verified sales data.

    BUSINESS SUMMARY:

    Total Revenue: ₹{metrics['total_revenue']:,.2f}

    Total Quantity Sold: {metrics['total_quantity']}

    Average Revenue per Record:
    ₹{metrics['average_revenue']:,.2f}

    VERIFIED PRODUCT ANALYSIS:

    {product_analysis}

    REVENUE BY REGION:

    {metrics['region_revenue'].to_string()}

    REVENUE BY CATEGORY:

    {metrics['category_revenue'].to_string()}

    USER QUESTION:

    {question}

    RULES:

    1. Use the verified product analysis for all product comparisons.
    2. Total quantity means the sum of Quantity, not the number of records.
    3. Total revenue means the sum of Quantity multiplied by Unit_Price.
    4. Never invent or modify numerical values.
    5. Do not confuse revenue with quantity sold.
    6. Do not assume that high revenue means high demand.
    7. Explain when information is unavailable.
    8. Give practical recommendations based on evidence.

    Answer in simple, professional English.
    """

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]
