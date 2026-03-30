import pandas as pd
import sqlite3

# Connect to the database
database = 'database.sqlite'
conn = sqlite3.connect(database)
print('Opened database successfully')

tables = pd.read_sql("""
    SELECT name
    FROM sqlite_master
    WHERE type='table';
""", conn)
tables

# 2. Check and display rows with null values in column nameOrganizationFrom in Draft table
null_draft = pd.read_sql("""
    SELECT *
    FROM Draft
    WHERE nameOrganizationFrom IS NULL;
""", conn)
null_draft

# 3. Display details of the five teams that were found earliest from Team table
earliest_teams = pd.read_sql("""
    SELECT *
    FROM Team
    ORDER BY Founding_Date ASC
    LIMIT 5;
""", conn)
earliest_teams

# 4. Display details of the five teams that were found latest from Team table
latest_teams = pd.read_sql("""
    SELECT *
    FROM Team
    ORDER BY Founding_Date DESC
    LIMIT 5;
""", conn)
latest_teams