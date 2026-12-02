#!/usr/bin/env python
# coding: utf-8

# # Week 1 Assessment
# 
# ## 1. Project Objective
# Analyze employee data using Python, NumPy, Pandas and Matplotlib.
# 
# ## 2. Data Loading
# Load the employee dataset using Pandas.
# 
# ## 3. Data Exploration
# Understand the dataset using info(), describe(), loc and iloc.
# 
# ## 4. Data Cleaning
# Handle missing salary values and duplicate records.
# 
# ## 5. Department Analysis
# Calculate employee count, average salary and maximum salary.
# 
# ## 6. Data Visualization
# Create charts to understand salary distribution.

# In[ ]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("../data/employees.csv")

display(df.head())

df.info()

display(df.describe())

display(df.loc[0:2, ["name", "salary"]])

display(df.iloc[0:3, 0:3])

display(df[df["salary"] > 50000])

