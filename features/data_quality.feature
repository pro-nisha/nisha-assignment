
Feature: Data Quality Validation using Great Expectations and dbt

  Scenario: Validate customer table schema
    Given customer data is loaded
    Then customer schema should match expectation

  Scenario: Validate order table data quality
    Given order data is loaded
    Then order table should pass data quality rules

  Scenario: Validate referential integrity
    Given customers and orders are loaded
    Then every order must have a valid customer
