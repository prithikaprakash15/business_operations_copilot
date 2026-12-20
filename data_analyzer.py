
import pandas as pd


def load_business_data(uploaded_file):

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)

    elif file_name.endswith(".xlsx"):
        df = pd.read_excel(uploaded_file)

    else:
        raise ValueError("Upload a CSV or Excel file.")

    return df


def analyze_business_data(df):

    summary = {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "column_names": list(df.columns),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum())
    }

    return summary


def calculate_sales_metrics(df):

    required_columns = [
        "Quantity",
        "Unit_Price",
        "Product",
        "Category",
        "Region"
    ]

    for column in required_columns:

        if column not in df.columns:
            raise ValueError(f"Missing required column: {column}")

    data = df.copy()

    data["Quantity"] = pd.to_numeric(
        data["Quantity"],
        errors="coerce"
    )

    data["Unit_Price"] = pd.to_numeric(
        data["Unit_Price"],
        errors="coerce"
    )

    if data[["Quantity", "Unit_Price"]].isnull().any().any():
        raise ValueError("Quantity and Unit_Price must contain valid numbers.")

    if (data[["Quantity", "Unit_Price"]] < 0).any().any():
        raise ValueError("Quantity and Unit_Price cannot be negative.")

    data["Revenue"] = (
        data["Quantity"] * data["Unit_Price"]
    )

    product_analysis = data.groupby("Product").agg(
        Total_Quantity=("Quantity", "sum"),
        Total_Revenue=("Revenue", "sum"),
        Average_Unit_Price=("Unit_Price", "mean")
    ).sort_values(
        by="Total_Revenue",
        ascending=False
    )

    region_revenue = data.groupby("Region")["Revenue"].sum()

    category_revenue = data.groupby("Category")["Revenue"].sum()

    metrics = {
        "total_revenue": data["Revenue"].sum(),
        "total_quantity": data["Quantity"].sum(),
        "average_revenue": data["Revenue"].mean(),
        "product_revenue": data.groupby("Product")["Revenue"].sum(),
        "product_analysis": product_analysis,
        "region_revenue": region_revenue,
        "category_revenue": category_revenue
    }

    return data, metrics
