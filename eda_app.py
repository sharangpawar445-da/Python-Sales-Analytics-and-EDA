import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


st.set_page_config(
    page_title = "Automated EDA Dashboard",
    page_icon = "📊",
    layout = "wide"
)

st.title = "📊 Automated EDA Dashboard"

st.write(
    "upload a CSV file to explore your dataset."
)

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV", 
    type = ["csv"]
)

if uploaded_file is None:
    st.info("Upload CSV file to get started.")
    st.stop()

try:
    df = pd.read_csv(uploaded_file)
except (pd.errors.EmptyDataError, pd.errors.ParserError, UnicodeDecodeError):
    st.error("Unable to read the csv file")
    st.stop()

if df.empty:
    st.warning("The uploaded dataset has no rows.")
    st.stop()

st.success("Dataset loaded successfully!")


st.header("Dataset Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Rows: ", df.shape[0])

col2.metric("Total Columns: ", df.shape[1])

col3.metric("Missing Values: ", int(df.isna().sum().sum()))

col4.metric("Duplicate Rows: ", int(df.duplicated().sum()))

tab1, tab2, tab3, tab4 = st.tabs([
    "Data Preview",
    "Statstics",
    "Missing Values",
    "Visualization"
])


with tab1:

    st.subheader("Dataset Preview")

    rows = st.slider(
        "Number of rows",
        1, max(2, len(df)), min(5, len(df))
    )

    st.dataframe(df.head(rows))

    st.subheader("Data Types")

    data_types = df.dtypes.astype("str").reset_index()

    data_types.columns = [
        "Column",
        "Data Type"
    ]

    st.dataframe(data_types)

with tab2:

    st.subheader("Summary Statistics")

    st.dataframe(df.describe(include="all"))

with tab3:

    st.subheader("Missing Value Analysis")

    missing = pd.DataFrame({
        "Missing Count": df.isna().sum(),
        "Missing Percentage": df.isna().mean() * 100
    })

    st.dataframe(missing)

    st.bar_chart(missing["Missing Count"])

with tab4:

    st.subheader("Numerical Visualization")

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.to_list()

    if numeric_columns:

        selected_column = st.selectbox(
            "Select Numerical Column",
            numeric_columns
        )

        values = df[selected_column].dropna()

        if not values.empty:

            fig, ax = plt.subplots()

            ax.hist(
                values,
                bins=10,
                color="skyblue",
                edgecolor="black"
            )

            ax.set_title(f"Distribution of {selected_column}")

            ax.set_xlabel(selected_column)

            ax.set_ylabel("Frequency")

            st.pyplot(fig)

            plt.close(fig)

        else:

            st.warning("No non missing values available")

    else:

        st.warning("No numerical columns found")

st.download_button(
    label="Downlaod Dataset",
    data = df.to_csv(index=False).encode("utf-8"),
    file_name="downloaded_dataset.csv",
    mime="text/csv"
)