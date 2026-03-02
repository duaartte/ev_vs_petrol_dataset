import streamlit as st
import pandas as pd
import kagglehub
import seaborn as sns
import matplotlib.pyplot as plt

#load dataset
path = kagglehub.dataset_download("tahirmohd/will-evs-replace-petrol-cars")
df = pd.read_csv(path + "\\ev_vs_petrol_dataset_v3.csv")

#title
st.title("EV vs Petrol Dataset")

sns.set_theme()

year_ct = df.groupby(["year", "region", "country"])[["total_vehicle_sales", 'ev_sales', 'petrol_car_sales', 'diesel_car_sales','fuel_price_usd_per_liter',
       'electricity_price_usd_per_kwh', "electricity_price_usd_per_kwh"]].sum().reset_index()

col1, col2 = st.columns(2)

year_ = df.groupby("year")[["total_vehicle_sales", 'ev_sales', 'petrol_car_sales',
                            'diesel_car_sales','fuel_price_usd_per_liter']].sum().reset_index()

yc = df.groupby(["year", "region"])[["avg_ev_range_km", "electricity_price_usd_per_kwh", ]].mean().reset_index()


with col1:
    st.header("Total Vehicle Sales Each Year")
    st.bar_chart(year_ct, x="year", y="total_vehicle_sales", x_label="Year", y_label="Total Vehicle Sales")

with col2:
    st.header("EV, Petrol and Diesel Cars Sales")
    st.area_chart(year_, x="year", y=["ev_sales", "petrol_car_sales", "diesel_car_sales"], x_label="Year", y_label="Total Vehicle Sales")



st.scatter_chart(yc, x="year", y="avg_ev_range_km")


ev_dominant = df.loc[df["is_ev_dominant"] == 1,:].groupby("country")[[
       'ev_sales', 'petrol_car_sales', 'diesel_car_sales',
       'total_vehicle_sales', 'ev_market_share', 'avg_ev_range_km', 'fuel_price_usd_per_liter',
       'electricity_price_usd_per_kwh', 'co2_emissions_transport_mt',
       ]].sum().reset_index()


fig, ax = plt.subplots()
c = st.container(border=True)
sns.set_theme()

ax.pie(ev_dominant["ev_market_share"], labels= ev_dominant["country"], colors=sns.color_palette("mako")[4:8], autopct='%1.1f%%')
ax.legend()
c.header("EV Market Share")
c.pyplot(fig)





fig1, axes = plt.subplots(nrows=1, ncols=3, figsize=(12, 6), sharex=True)
sns.barplot(ev_dominant, x="country", y="ev_sales", hue="country", palette="rocket", ax=axes[0])
sns.barplot(ev_dominant, x="country", y="co2_emissions_transport_mt", ax=axes[1], hue="country" ,palette="flare")
sns.barplot(ev_dominant, x="country", y="avg_ev_range_km", hue="country", ax=axes[2], palette="viridis")
axes[0].set_title("Total EV Sales")
axes[0].set_ylabel("EV Sales")
axes[1].set_ylabel("CO2 Emissions")
axes[1].set_title("CO2 Emissions Transport")
axes[2].set_title("Average EV Range (Km)")
axes[2].set_ylabel("EV Range (Km)")

st.pyplot(fig1)

