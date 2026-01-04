
from behave import given, then
import pandas as pd

@given('customer data is loaded')
def step_customer(context):
    context.customers = pd.read_csv('data/customers.csv')

@then('customer schema should match expectation')
def step_schema(context):
    assert 'customer_id' in context.customers.columns

@given('order data is loaded')
def step_orders(context):
    context.orders = pd.read_csv('data/orders.csv')

@then('order table should pass data quality rules')
def step_quality(context):
    assert context.orders.isnull().sum().sum() == 0

@then('every order must have a valid customer')
def step_fk(context):
    assert context.orders['customer_id'].isin(context.customers['customer_id']).all()
