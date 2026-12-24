print("BANKING PROJECT STARTED!")
print("Python is working correctly!")
import pandas as pd
import numpy as np
import random

np.random.seed(42)
random.seed(42)

num_customer = 10000

cities=["Colombo","Kandy","Galle","jaffna","Matara","Kurunegala","Anuradhapura","Polonnaruwa","Badulla","Trincomalee","Batticaloa","Ampara","Kegalle","Ratnapura","Nuwara Eliya","Matale"]
occupations=["Engineer","Doctor","teacher","Farmer","Businessman","Nurse","Lawyer","Accountant","Goverment Employee","Student","Driver","Artist","Business Owner","Chef","Pilot"]

customers=pd.DataFrame({
    "Customer ID":range(1,num_customer+1),

    "age":np.random.randint(18,75,num_customer),

    "gender":np.random.choice(["Male","Female"],num_customer),

    "city":np.random.choice(cities,num_customer),

    "occupation":np.random.choice(occupations,num_customer),

    "annual_income":np.random.randint(300000,1500000,num_customer),

    "registration_date": pd.to_datetime(
        np.random.choice(
            pd.date_range("2020-01-01", "2026-01-01"),
            num_customer
        )
    )
})

print(customers.head())

customers.to_csv("dataset/customers.csv", index=False)

print("Customer dataset successfully generated!")

    


