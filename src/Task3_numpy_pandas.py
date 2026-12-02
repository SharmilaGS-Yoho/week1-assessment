import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


marks = np.array([
    [80, 75, 90],
    [85, 88, 92],
    [70, 65, 80],
    [95, 90, 98]
])

print("Marks:")
print(marks.shape)
# subject_avg = np.mean(marks, axis=0)
# print("Subject averages:", subject_avg)
student_avg = np.mean(marks, axis=1)
print("Student averages:", student_avg)
# updated_marks = marks + 5
# print("Updated marks:",updated_marks)
# weights = np.array([0.4, 0.3, 0.3])
# weighted_scores = np.dot(marks, weights)
# print("Weighted scores:", weighted_scores)


#pandas

df = pd.read_csv("data/employees.csv")
# print(df.info())
# print(df.describe())
# print(df.loc[0:2, ["name", "salary"]])
# print(df.iloc[0:2, 0:3])
# high_salary = df[df["salary"] > 50000]
# print(high_salary)





employees_df = df.copy()

# add 2 missing value

employees_df.loc[1, "salary"] = np.nan
employees_df.loc[4, "salary"] = np.nan

# add i duplicate row
employees_df = pd.concat(
    [employees_df, employees_df.iloc[[0]]],
    ignore_index=True
)


# print( employees_df["salary"].isnull().sum())
# print( employees_df.duplicated().sum())
# print(employees_df)

median_salary = employees_df["salary"].median()
employees_df["salary"] = employees_df["salary"].fillna(median_salary)

employees_df = employees_df.drop_duplicates()


employees_df["id"] = employees_df["id"].astype(int)
employees_df["salary"] = employees_df["salary"].astype(int)

# print("\nAfter cleaning:")
# print(employees_df.isnull().sum().sum())
# print(employees_df.duplicated().sum())
# print(employees_df)


department_count = employees_df.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
).reset_index()


print("Headcount")
for i, row in department_count.iterrows():
    print(row["department"], row["headcount"])

departments = pd.read_csv("data/departments.csv")

inner_join = pd.merge(
    department_count,
    departments,
    on="department",
    how="inner"
)

# print("\nInner Join:")
# print(inner_join)

left_join = pd.merge(
    department_count,
    departments,
    on="department",
    how="left"
)

# print("\nLeft Join:")
# print(left_join)

outer_join = pd.merge(
    department_count,
    departments,
    on="department",
    how="outer"
)

# print("\nOuter Join:")
# print(outer_join)

no_employees = outer_join[
    outer_join["headcount"].isna()
]


print("Outer Join, Departments with no employees:",no_employees["department"].tolist())



# Create 4 charts (bar, histogram, scatter, line) 





average_salary = employees_df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))

plt.bar(
    average_salary.index,
    average_salary.values,
    label="Average Salary"
)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()

plt.savefig("reports/charts/bar_chart.png")
plt.show()
plt.close()


#Insight for bar chart-  Finance has the highest average salary among the four departments.


plt.figure(figsize=(8, 5))

plt.hist(
    employees_df["salary"],
    bins=5,
    label="Employee Salary"
)

plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.legend()

plt.savefig("reports/charts/histogram.png")
plt.show()
plt.close()


# Insight for histogram - The histogram shows how many employees fall within each salary range.


plt.figure(figsize=(8, 5))

plt.scatter(
    employees_df["id"],
    employees_df["salary"],
    label="Employee Salary"
)

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()

plt.savefig("reports/charts/scatter_plot.png")
plt.show()
plt.close()

#Insight for scatter -Employee salaries vary across IDs, with no obvious pattern implied by the ID numbers.


plt.figure(figsize=(8, 5))

plt.plot(
    employees_df["name"],
    employees_df["salary"],
    marker="o",
    label="Employee Salary"
)

plt.title("Employee Salary Comparison")
plt.xlabel("Employee Name")
plt.ylabel("Salary")
plt.xticks(rotation=45)
plt.legend()

plt.tight_layout()
plt.savefig("reports/charts/line_chart.png")
plt.show()
plt.close()


#Insights for Line Chart - Karthik has the highest salary, while Arun has the lowest salary after cleaning.

