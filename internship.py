import pandas as pd
import matplotlib.pyplot as plt
main_file = pd.read_csv("Amazon Sale Report1.csv")
main_file.drop(["New","PendingS","index"],axis = 1,inplace = True)
main_file["fulfilled-by"] = main_file["fulfilled-by"].fillna("not shipped")

main_file["Amount"] = pd.to_numeric(main_file["Amount"], errors="coerce")
a = main_file.groupby("ship-state")["Amount"].sum().sort_values(ascending = False).head(4)

z = a.reset_index()
z.columns = ["state","sales"]

m = main_file["Courier Status"].value_counts().sort_values(ascending = False)
l = m.reset_index()
l.columns = ["cateogry","number of packed or not"]


final = main_file.groupby("Category")["Amount"].sum().sort_values(ascending = False).head(4)
fina = final.reset_index()
fina.columns = ["cate","amou"]


last = main_file.groupby("Category")["Qty"].sum().sort_values(ascending = False).head(4)
las = last.reset_index()
las.columns = ["Cateo","no_of_quanties"]

fig,ax = plt.subplots(2,2,facecolor = "skyblue")
ax[0,0].bar(z["state"],z["sales"],color = ["blue","red","green","purple","yellow"])
ax[0,0].set_title("top 4 states with high amount of sales")
ax[0,0].set_facecolor("skyblue")
ax[0,0].set_xlabel("amount")
ax[0,0].set_ylabel("states")
ax[0,0].grid(True)
ax[0,0].set_axisbelow(True)

ax[0,1].pie(l["number of packed or not"],labels = l["cateogry"],autopct = "%.1f%%",explode = [0.0,0.1,0.0,0.1],shadow = True)
ax[0,1].set_title("cateogry wised courier-status")

ax[1,0].plot(las["Cateo"],las["no_of_quanties"],label = "no_of_quantites",marker = "o")
ax[1,0].set_facecolor("skyblue")
ax[1,0].set_xlabel("no_of_quantites")
ax[1,0].set_ylabel("category")
ax[1,0].set_title("no of quantites saled")
ax[1,0].grid(True)
ax[1,0].set_axisbelow(True)

ax[1,1].bar(fina["cate"], fina["amou"], color="orange")
ax[1,1].set_title("Top 4 Categories by Sales Amount")
ax[1,1].set_xlabel("Category")
ax[1,1].set_ylabel("Sales Amount")
ax[1,1].set_facecolor("skyblue")
for i, val in enumerate(fina["amou"]):
    ax[1, 1].text(i, val, str(val), ha="center", va="bottom", fontweight="bold")

plt.tight_layout()
plt.suptitle("Amazon sales Dashboard")
plt.show()
