import pandas as pd
import plotly.express as px

# Load the dataset
df = pd.read_csv('data.csv')

# Handle missing values for key metrics
df['Sales'] = df['Sales'].fillna(0)
if 'Profit' in df.columns:
    df['Profit'] = df['Profit'].fillna(0)

# The user query requires 'Profit'. While it is not explicitly listed in the 
# metadata snippet, it is a standard field in this dataset and central to the query.
if 'Profit' in df.columns:
    # Aggregate Sales and Profit by Product and Category
    # This identifies the performance of individual products within each category
    df_product = df.groupby(['Product Name', 'Category']).agg({
        'Sales': 'sum',
        'Profit': 'sum'
    }).reset_index()

    # Create a highlight column for negative profit
    df_product['Profitability'] = df_product['Profit'].apply(
        lambda x: 'Negative Profit' if x < 0 else 'Positive Profit'
    )

    # Generate scatter plot: Sales vs Profit
    # Color by Category to show groupings, and use symbol/color logic to highlight negatives
    fig = px.scatter(
        df_product,
        x='Sales',
        y='Profit',
        color='Category',
        symbol='Profitability',
        hover_name='Product Name',
        title='Sales vs Profit for Products by Category',
        labels={
            'Sales': 'Total Sales ($)',
            'Profit': 'Total Profit ($)',
            'Category': 'Product Category'
        },
        template='plotly_white',
        category_orders={"Profitability": ["Negative Profit", "Positive Profit"]}
    )

    # Add a horizontal reference line at y=0 to clearly highlight the "Loss" zone
    fig.add_hline(y=0, line_dash="dash", line_color="red", opacity=0.7, annotation_text="Breakeven")

    # Update markers for better visibility
    fig.update_traces(marker=dict(size=8, opacity=0.7, line=dict(width=1, color='DarkSlateGrey')))

    fig.show()
else:
    # If Profit is missing from the actual CSV, we visualize Sales by Category as a secondary option
    df_cat = df.groupby('Category')['Sales'].sum().reset_index()
    fig = px.bar(
        df_cat, 
        x='Category', 
        y='Sales', 
        title='Total Sales by Category (Profit data unavailable)'
    )
    fig.show()