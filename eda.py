import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data/bank-additional-full.csv', sep=';')

print("First 5 Rows")
print(df.head())

print("\nDataset Shape")
print(df.shape)

print("\nDataset information")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nSummary Statistics:")
print(df.describe())

#visualization:::::::

#Subscription Count:
plt.figure(figsize=(6,4))
df["y"].value_counts().plot(kind="bar")

plt.title("Term Deposit Subscription")
plt.xlabel("Subscribed")
plt.ylabel("Count")

plt.tight_layout()
plt.savefig("visualizations/subscription_count.png")
plt.show()

#Job Distribution:
plt.figure(figsize=(8,5))
df["job"].value_counts().plot(kind="bar")

plt.title("Customers by Job")
plt.xlabel("Job")
plt.ylabel("Count")

plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("visualizations/job_distribution.png")
plt.show()

#Age Distribution:
plt.figure(figsize=(7,5))
plt.hist(df["age"], bins=20)

plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("visualizations/age_distribution.png")
plt.show()


#Contact Method:
plt.figure(figsize=(5,4))
df["contact"].value_counts().plot(kind="pie", autopct="%1.1f%%")

plt.title("Contact Method")
plt.ylabel("")

plt.tight_layout()
plt.savefig("visualizations/contact_method.png")
plt.show()

#Previous Campaign Outcome:
plt.figure(figsize=(6,4))
df["poutcome"].value_counts().plot(kind="bar")

plt.title("Previous Campaign Outcome")
plt.xlabel("Outcome")
plt.ylabel("Count")

plt.tight_layout()
plt.savefig("visualizations/campaign_outcome.png")
plt.show()