import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Set page config
st.set_page_config(page_title="Breast Cancer Data Explorer", layout="wide")

# Title
st.title("Breast Cancer Dataset Explorer")

# Upload CSV
uploaded_file = st.file_uploader("Upload Breast Cancer Dataset", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    
    st.subheader("Data Preview")
    st.dataframe(df.head())

    # Basic info
    st.write("Shape of dataset:", df.shape)
    st.write("Missing values per column:")
    st.write(df.isnull().sum())

    # Select column to analyze
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
    cat_cols = df.select_dtypes(include='object').columns.tolist()

    st.sidebar.title("Graph Options")
    graph_type = st.sidebar.selectbox("Select graph", [
        "Histogram", "Boxplot", "Heatmap", "Pairplot", "Countplot"
    ])

    # Plot based on selection
    if graph_type == "Histogram":
        col = st.sidebar.selectbox("Select numeric column", numeric_cols)
        fig, ax = plt.subplots()
        sns.histplot(df[col], kde=True, ax=ax)
        st.pyplot(fig)

    elif graph_type == "Boxplot":
        col = st.sidebar.selectbox("Select numeric column", numeric_cols)
        fig, ax = plt.subplots()
        sns.boxplot(x=df[col], ax=ax)
        st.pyplot(fig)

    elif graph_type == "Heatmap":
        fig, ax = plt.subplots(figsize=(10, 8))
        corr = df[numeric_cols].corr().round(2)
        sns.heatmap(corr, annot=True, cmap='coolwarm', ax=ax)
        st.pyplot(fig)

    elif graph_type == "Pairplot":
        st.write("Generating pairplot... may take a moment.")
        fig = sns.pairplot(df[numeric_cols])
        st.pyplot(fig)

    elif graph_type == "Countplot":
        if cat_cols:
            col = st.sidebar.selectbox("Select categorical column", cat_cols)
            fig, ax = plt.subplots()
            sns.countplot(x=col, data=df, ax=ax)
            plt.xticks(rotation=45)
            st.pyplot(fig)
        else:
            st.warning("No categorical columns found.")

else:
    st.info("Please upload a CSV file to begin.")
