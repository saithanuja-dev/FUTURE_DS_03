
import pandas as pd

df = pd.read_csv("bank.csv", sep=";")

print("Columns:")
print(df.columns)

print("\nFirst 5 Rows:")
print(df.head())



conversion = df["y"].value_counts()

print("\nCONVERSION DISTRIBUTION")
print(conversion)



import matplotlib.pyplot as plt

stages = ["Visitors", "Converted"]
values = [4521, 521]

plt.figure(figsize=(6,4))
plt.bar(stages, values)

plt.title("Marketing Funnel")
plt.ylabel("Number of Users")

plt.tight_layout()
plt.savefig("conversion_funnel.png", dpi=300)

print("conversion_funnel.png created")



channel_performance = pd.crosstab(df["contact"], df["y"])

print("\nCHANNEL PERFORMANCE")
print(channel_performance)

channel_performance.plot(kind="bar", figsize=(8,5))

plt.title("Channel Performance Analysis")
plt.xlabel("Contact Type")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("channel_performance.png", dpi=300)

print("channel_performance.png created")


campaign_analysis = df.groupby("campaign")["y"].count().head(10)

print("\nCAMPAIGN PERFORMANCE")
print(campaign_analysis)

campaign_analysis.plot(kind="bar", figsize=(8,5))

plt.title("Campaign Performance")
plt.xlabel("Campaign Contacts")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("campaign_performance.png", dpi=300)

print("campaign_performance.png created")



import matplotlib.pyplot as plt

stages = ["Total Users", "Converted Users"]
values = [4521, 521]

dropoff = values[0] - values[1]

print("\nDROPOFF USERS:", dropoff)

plt.figure(figsize=(6,4))
plt.bar(stages, values)

plt.title("Funnel Drop-off Analysis")
plt.ylabel("Number of Users")

plt.tight_layout()
plt.savefig("dropoff_analysis.png", dpi=300)

print("dropoff_analysis.png created")