import os, requests, datetime as dt, pandas as pd

TOKEN = os.environ.get("TRAVELPAYOUTS_TOKEN")
ORIGINS = ["CLE","CAK"]

def get_offers(origin):
    url = f"https://api.travelpayouts.com/v2/prices/latest"
    params = {
        "origin": origin,
        "token": TOKEN,
        "currency": "usd",
        "limit": 200,
        "period_type": "month"
    }
    r = requests.get(url, params=params, timeout=30)
    r.raise_for_status()
    return r.json()["data"]

hist_file = "history.csv"
if os.path.exists(hist_file):
    history = pd.read_csv(hist_file)
else:
    history = pd.DataFrame(columns=["origin","city_to","price","dpt","airline","deep_link"])

deals = []
for o in ORIGINS:
    flights = get_offers(o)
    for f in flights:
        deals.append({
            "origin": o,
            "city_to": f["destination"],
            "price": f["price"],
            "airline": f.get("airline",""),
            "dpt": f.get("departure_at","")[:10],
            "deep_link": f"https://www.aviasales.com/search/{o}{f['destination']}{f['departure_at'][:10].replace('-','')}"
        })

df = pd.DataFrame(deals)
history = pd.concat([history, df[history.columns]], ignore_index=True)
history.to_csv(hist_file, index=False)

medians = history.groupby(["origin","city_to"])["price"].median()

def is_deal(row):
    key = (row["origin"], row["city_to"])
    if key in medians:
        return row["price"] <= 0.7 * medians[key]
    return False

df["is_deal"] = df.apply(is_deal, axis=1)
deals_today = df[df["is_deal"]].sort_values("price").head(10)

with open("deals.md","w",encoding="utf-8") as f:
    f.write("# ✈️ Cleveland Flight Deals (Travelpayouts)\n\n")
    f.write(f"_Generated {dt.date.today().isoformat()}_\n\n")
    if deals_today.empty:
        f.write("No standout deals today. Check back tomorrow!\n")
    else:
        for _,row in deals_today.iterrows():
            f.write(f"## {row.origin} → {row.city_to}\n")
            f.write(f"- Price: **${row.price}**\n")
            f.write(f"- Airline: {row.airline}\n")
            f.write(f"- Depart: {row.dpt}\n")
            f.write(f"- [Book here]({row.deep_link})\n\n")
