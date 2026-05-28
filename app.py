import streamlit as st
import requests
import pandas as pd

# ======================================================
# BACKEND URL
# ======================================================

server = st.secrets["be_server_url"]

# ======================================================
# TITLE
# ======================================================

st.title("Expense Tracker App")

# ======================================================
# SIDEBAR
# ======================================================

menu = st.sidebar.selectbox(
    "Select Option",
    [
        "Add Expense",
        "View Expenses"
    ]
)

# ======================================================
# ADD EXPENSE
# ======================================================

if menu == "Add Expense":

    st.header("Add Expense")

    expense_title = st.text_input("Expense Title")

    expense_amount = st.number_input(
        "Expense Amount",
        min_value=1.0
    )

    expense_category = st.selectbox(
        "Expense Category",
        [
            "Food",
            "Travel",
            "Shopping",
            "Bills",
            "Entertainment",
            "Other"
        ]
    )

    payment_type = st.selectbox(
        "Payment Type",
        [
            "Cash",
            "UPI",
            "Card",
            "Net Banking"
        ]
    )

    expense_created_date = st.date_input(
        "Expense Date"
    )

    expense_description = st.text_area(
        "Expense Description"
    )

    if st.button("Add Expense"):

        payload = {

            "expense_title": expense_title,

            "expense_amount": expense_amount,

            "expense_category": expense_category,

            "payment_type": payment_type,

            "expense_created_date": str(expense_created_date),

            "expense_description": expense_description
        }

        response = requests.post(
            f"{server}/add_expense",
            json=payload
        )

        st.write(response.status_code)

        st.write(response.json())

# ======================================================
# VIEW EXPENSES
# ======================================================

if menu == "View Expenses":

    st.header("All Expenses")

    response = requests.get(
        f"{server}/get_expenses"
    )

    data = response.json()

    if "expenses" in data:

        df = pd.DataFrame(
            data["expenses"]
        )

        st.dataframe(df)

    else:

        st.error(data)