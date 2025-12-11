import streamlit as st
import dashboard_utils as utils

st.set_page_config(
    page_title="Instacart Online Retail Dashboard",
    page_icon=":shopping:",
    layout="wide",
)

st.html('''
<style>
    .stTabs [data-baseweb="tab-list"] button [data-testid="stMarkdownContainer"] p {
        font-size: 1.1rem;
    }
</style>
''')

st.title("Instacart Online Retail Dashboard")

overview_tab, pi_tab, cpb_tab, about_tab = st.tabs(["Overview", "Product Insights", "Customer Purchase Behaviour", "About Data"])

with overview_tab:
    st.header("Business Overview")
    
    col1, col2, col3 = st.columns(3, gap="large")
    with col1:
        col11, col12 = st.columns(2, gap="large")
        with col11:
            total_sales = utils.get_total_sales()
            st.metric(label="Total Sales", value=utils.format_number(total_sales), border=True)
        with col12:
            total_orders = utils.get_total_orders()
            st.metric(label="Total Orders", value=utils.format_number(total_orders), border=True)
        with st.expander("Why is this metrics important?"):
            st.subheader("Market Basket Analysis")
            st.write("""With over 900k purchases in 90k orders, there is an average of 10 items per order.
                     Which is pretty ideal for Market Basket Analysis as it relies on having frequent items within orders.
                     We could use the rules generated from Market Basket Analysis to drive the sales of less frequent items using popular items.""")
            
    with col2:
        col21, col22 = st.columns(2, gap="large")
        with col21:
            total_products = utils.get_total_products()
            st.metric(label="Number of Products", value=utils.format_number(total_products), border=True)
        with col22:
            total_customers = utils.get_total_customers()
            st.metric(label="Unique Customers", value=utils.format_number(total_customers), border=True)
        with st.expander("Why is this metrics important?"):
            st.subheader("Collaborative Filtering")
            st.write("""With many unique users and a wide range of items, there can be lots of overlapping purchases.
                    This means that we can create a useful user-item matrix, calculate similarities and build collaborative recommendation systems.""")
    
    with col3:
        col31, col32 = st.columns(2, gap="large")
        with col31:
            total_departments = utils.get_total_departments()
            st.metric(label="Departments", value=utils.format_number(total_departments), border=True)
        with col32:
            total_aisles = utils.get_total_aisles()
            st.metric(label="Aisles", value=utils.format_number(total_aisles), border=True)
        with st.expander("Why is this metrics important?"):
            st.subheader("Content-Based Filtering")
            st.write("""These metrics suggest that we have rich and diverse metadata for products which is important for content-based filtering as it measures similarity between each item for recommendation.
                     This is very useful for recommending low-sale items.""")
        
    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.subheader("Sales by Day of Week")
        st.bar_chart(
            utils.get_sales_dow(), 
            x="order_dow", 
            y="count",
            x_label="Day of Week",
            y_label="Sales",
            sort=False)
    with col2:
        st.subheader("Sales by Time of Day")
        st.line_chart(
            utils.get_sales_hod(), 
            x="order_hour_of_day", 
            y="count",
            x_label="Hour of Day",
            y_label="Sales")
        
with pi_tab:
    st.header("Product Insights")
    
    col1, col2 = st.columns([1,2], gap="large")
    with col1:
        st.subheader("Sales by Product")
        st.write(utils.get_sales_by_product())
        with st.expander("Why is this insight important?"):
            st.write("""This indicate that the distribution of sales is highly concentrated on lower sale count and falls flat on higher end.
                     Which means that our recommendation system gonna struggle if we continue without removing at least products with only 1 sale.""")
            st.write("""
                     - Collaborative Filtering requires items with high purchase frequency to be able to recommend well.
                     - Market Basket Analysis requires items with repetitive patterns together to be able to extract meaningful rules.""")
            
    with col2:
        st.subheader("Top 10 Most Popular Products")
        st.bar_chart(
            utils.get_top10_products(),
            x='product_name',
            y='count',
            x_label='Product',
            y_label='Total Sales',
            sort=False
        )
        
with cpb_tab:
    st.header("Customer Purchase Behaviours")
    
    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.subheader("Purchases by Customers")
        st.plotly_chart(utils.show_purchases_by_customer())
        with st.expander("Why this is suitable for Machine Learning models"):
            st.subheader("Collaborative Filtering")
            st.write("""This means that most customers made multiple purchases, which is important because collaborative filtering uses overlapping user behaviours to identify similarities.
                     When users buy several products across different orders, it creates enough interaction data for the algorithm to learn meaningful user–user and item–item relationships.
                     However there are some user with only 1 purchase, which could create sparsity and reduces the performance of the recommendation system.""")
            
    with col2:
        st.subheader("Amount of Items by Orders")
        st.plotly_chart(utils.show_items_by_orders())
        with st.expander("Why this is suitable for Machine Learning models"):
            st.subheader("Market Basket Analysis")
            st.write("""Most of the orders contain 2 to 20 items, which means we can apply market basket analysis to find association rules which can be used to drive sales of less popular items by pairing it with popular items.""")
        
with about_tab:
    st.header("About Dataset")
    st.write("Instacart, a grocery ordering and delivery app, open-sourced this dataset containing 34 million order with anonymized customer data.")
    st.write("The dataset contains order data, products with the departments and aisles they are in, and customer id.")
    st.write("""
            This makes it suitable for 
            - **Content-Based Recommendation** for each item user is browsing
            - **User-User Collaborative Recommendation** for what similar customers are buying
            - **Item-Item Collborative Recommendation** for what a customer would like based on their previous buying history
            - **Market Basket Analysis** for driving the sales of less popular items using famous options""")
    st.write("""Dataset: https://www.kaggle.com/datasets/yasserh/instacart-online-grocery-basket-analysis-dataset.""")
    st.info("**Due to the resource limiations, I have reduced the size of the dataset by only selecting 1 million transactions, filtered by 10 departments.**")