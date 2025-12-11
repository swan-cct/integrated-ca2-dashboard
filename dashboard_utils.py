import pandas as pd
import streamlit as st
import plotly.express as px

@st.cache_data(show_spinner=True)
def _load_data() -> pd.DataFrame:
    _df = pd.read_csv("data/instacart_merged.csv")
    return _df

_df = _load_data()

def get_data() -> pd.DataFrame:
    print(_df.info())
    return _df

@st.cache_data(show_spinner=True)
def get_total_sales() -> int:
    return _df.shape[0]

@st.cache_data(show_spinner=True)
def get_total_orders() -> int:
    return len(_df["order_id"].unique())

@st.cache_data(show_spinner=True)
def get_total_products() -> int:
    return len(_df["product_id"].unique())

@st.cache_data(show_spinner=True)
def get_total_customers() -> int:
    return len(_df["user_id"].unique())

@st.cache_data(show_spinner=True)
def get_total_departments() -> int:
    return len(_df["department"].unique())

@st.cache_data(show_spinner=True)
def get_total_aisles() -> int:
    return len(_df["aisle"].unique())

@st.cache_data(show_spinner=True)
def get_sales_dow() -> pd.DataFrame:
    day_map = {
        0: "Sunday",
        1: "Monday",
        2: "Tuesday",
        3: "Wednesday",
        4: "Thursday",
        5: "Friday",
        6: "Saturday"
    }
    sales_dow = _df.groupby(by=["order_dow"]).size().reset_index(name="count")
    sales_dow["order_dow"] = sales_dow["order_dow"].map(day_map)
    return sales_dow

@st.cache_data(show_spinner=True)
def get_sales_hod() -> pd.DataFrame:
    sales_hod = _df.groupby(by=["order_hour_of_day"]).size().reset_index(name="count")
    return sales_hod

@st.cache_data(show_spinner=True)
def get_sales_by_product() -> pd.DataFrame:
    product_sales_counts = _df["product_id"].value_counts().reset_index()
    product_sales_counts.rename({"count": "sales"}, inplace=True, axis=1)
    sales_products = product_sales_counts.groupby(by=["sales"]).size().reset_index(name="products")
    
    sales_dict = {'< 10': 0, '10-100': 1, '100-499': 2, '500-999': 3, '1000+': 4} 
    def bin_sales(row):
        if row['sales'] < 10:
            return '< 10'
        elif row['sales'] < 100:
            return '10-100'
        elif row['sales'] < 500:
            return '100-499'
        elif row['sales'] < 1000:
            return '500-999'
        elif row['sales'] >= 1000:
            return '1000+'
    
    sales_products['total sales'] = sales_products.apply(bin_sales, axis=1)
    sales_products_grouped_total = (sales_products
                .groupby(by='total sales')['products']
                .sum()
                .sort_index(key=lambda x: x.map(sales_dict)))
    
    return sales_products_grouped_total

@st.cache_data(show_spinner=True)
def get_top10_products() -> pd.DataFrame:
    top10_products = _df["product_name"].value_counts().reset_index().iloc[:10]
    return top10_products

@st.cache_data(show_spinner=True)
def get_purchases_by_customer() -> pd.DataFrame:
    user_purchase_counts = _df["user_id"].value_counts().reset_index()
    user_purchase_counts.rename({"count": "purchases"}, inplace=True, axis=1)
    purchases_user = user_purchase_counts.groupby(by=["purchases"]).size().reset_index(name="users")
    return purchases_user

def show_purchases_by_customer():
    purchases_by_customer = get_purchases_by_customer()
    fig = px.histogram(
        purchases_by_customer, 
        x="purchases",
        y="users",
        nbins=100)
    fig.update_layout(bargap=0.1)
    return fig

@st.cache_data(show_spinner=True)
def get_items_by_order() -> pd.DataFrame:
    order_item_counts = _df["order_id"].value_counts().reset_index()
    print(order_item_counts)
    order_item_counts.rename({"count": "items"}, inplace=True, axis=1)
    order_items = order_item_counts.groupby(by=["items"]).size().reset_index(name="orders")
    return order_items

def show_items_by_orders():
    order_items = get_items_by_order()
    fig = px.histogram(
        order_items, 
        x="items",
        y="orders",
        nbins=50)
    fig.update_layout(bargap=0.2)
    return fig

def format_number(number) -> str:
    return f"{number:,}"