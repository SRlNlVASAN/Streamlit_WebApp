import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import math

st.title("Home Loan EMI Calculator 🏡")

st.write("### Enter the details :")
col1, col2 = st.columns(2)
home_value = col1.number_input("Home Value (in ₹)", min_value=0, value=2000000)
down_payment = col1.number_input("Down Payment (in ₹)", min_value=0, value=400000)
interest_rate = col2.number_input("Interest Rate (in %)", min_value=0.0, value=7.35)
loan_term = col2.number_input("Loan Term (in years)", min_value=1, value=15)

# Calculate the repayments.
loan_amount = home_value - down_payment
monthly_interest_rate = (interest_rate / 100) / 12
number_of_payments = loan_term * 12

if monthly_interest_rate > 0:
    monthly_payment = (
        loan_amount
        * (monthly_interest_rate * (1 + monthly_interest_rate) ** number_of_payments)
        / ((1 + monthly_interest_rate) ** number_of_payments - 1)
    )
else:
    monthly_payment = loan_amount / number_of_payments


# Display the repayments.
total_payments = monthly_payment * number_of_payments
total_interest = total_payments - loan_amount

st.divider()

st.write("### Repayments :")
col1, col2, col3 = st.columns(3)
col1.metric(label="Monthly EMI", value=f"₹{monthly_payment:,.2f}")
col2.metric(label="Total Repayments", value=f"₹{total_payments:,.0f}")
col3.metric(label="Total Interest", value=f"₹{total_interest:,.0f}")


# Create a data-frame for remining loan amount and time
schedule = []
remaining_balance = loan_amount

for i in range(1, number_of_payments + 1):
    interest_payment = remaining_balance * monthly_interest_rate
    principal_payment = monthly_payment - interest_payment
    remaining_balance -= principal_payment
    year = math.ceil(i / 12)  # Calculate the year into the loan
    schedule.append(
        [
            i,
            monthly_payment,
            principal_payment,
            interest_payment,
            remaining_balance,
            year,
        ]
    )

df = pd.DataFrame(
    schedule,
    columns=["Month", "Payment", "Principal", "Interest", "Remaining Balance", "Year"],
)

st.divider()

# Display the data-frame as a chart.
st.write("### Payment Schedule :")
payments_df = df[["Year", "Remaining Balance"]].groupby("Year").min()
st.line_chart(payments_df)

#css element for background color
st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://images.unsplash.com/photo-1444676632488-26a136c45b9b?q=80&w=737&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D");
        background-size: cover;
    }
    </style>
    """,
    unsafe_allow_html=True
)