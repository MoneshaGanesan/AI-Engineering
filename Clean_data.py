# Mini project: cleaning messy CSV files with pandas
import pandas as pd

# ---------- 1. ORDERS ----------
orders = pd.read_csv("orders_messy.csv")
print("Orders rows before:", len(orders))

# Remove repeated rows
orders = orders.drop_duplicates()


# Make the text look the same
orders["category"] = orders["category"].str.strip().str.title()
orders["status"] = orders["status"].str.strip().str.title()


# Fix the date column (it has two formats)
orders["order_date"] = pd.to_datetime(orders["order_date"], format="mixed")



# Remove the $ sign and change total into a number
orders["total"] = orders["total"].str.replace("$", "", regex=False)
orders["total"] = orders["total"].astype(float)



# Fill empty payment methods
orders["payment_method"] = orders["payment_method"].fillna("Unknown")

# Keep only sensible quantities (1 to 20)
orders = orders[orders["quantity"] >= 1]
orders = orders[orders["quantity"] <= 20]

#to check the data after cleaning, uncomment the line below
# print(orders.to_string())


print("Orders rows after:", len(orders))
orders.to_csv("orders_clean.csv", index=False)



---------- 2. STUDENTS ----------
students = pd.read_csv("students_messy.csv")
print("Students rows before:", len(students))


# Remove repeated rows
students = students.drop_duplicates()

# Make the text look the same
students["name"] = students["name"].str.strip().str.title()
students["tutoring"] = students["tutoring"].replace("Y", "Yes")
students["tutoring"] = students["tutoring"].replace("N", "No")


# Keep a value only if it is between 0 and 100, otherwise make it empty
students["attendance_pct"] = students["attendance_pct"].where(students["attendance_pct"].between(0, 100))
students["math"] = students["math"].where(students["math"].between(0, 100))
students["science"] = students["science"].where(students["science"].between(0, 100))


#to check the data after cleaning, uncomment the line below
# print(students.to_string())


print("Students rows after:", len(students))
students.to_csv("students_clean.csv", index=False)


# ---------- 3. WEATHER ----------
weather = pd.read_csv("weather_messy.csv")
print("Weather rows before:", len(weather))

weather = weather.drop_duplicates()

weather["city"] = weather["city"].str.strip().str.title()
weather["condition"] = weather["condition"].str.strip().str.title()
weather["date"] = pd.to_datetime(weather["date"], format="mixed")

# Make impossible values empty
weather["max_temp_c"] = weather["max_temp_c"].where(weather["max_temp_c"].between(-50, 55))
weather["min_temp_c"] = weather["min_temp_c"].where(weather["min_temp_c"].between(-50, 55))
weather["humidity_pct"] = weather["humidity_pct"].where(weather["humidity_pct"].between(0, 100))

#to check the data after cleaning, uncomment the line below
# print(weather.to_string())

print("Weather rows after:", len(weather))
weather.to_csv("weather_clean.csv", index=False)