import io, zipfile, time, requests
from datetime import date, timedelta
from pathlib import Path

out = Path("bhavcopy"); out.mkdir(exist_ok=True)
url = "https://nsearchives.nseindia.com/content/cm/BhavCopy_NSE_CM_0_0_0_{}_F_0000.csv.zip"
d = date(2025, 1, 1)

while d <= date(2026, 12, 22):
    name = f"BhavCopy_NSE_CM_0_0_0_{d:%Y%m%d}_F_0000.csv"
    if d.weekday() < 5 and not (out / name).exists():
        for attempt in range(3):
            try:
                r = requests.get(url.format(f"{d:%Y%m%d}"),
                    headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
                if r.ok:
                    zipfile.ZipFile(io.BytesIO(r.content)).extractall(out)
                else:
                    print(d, r.status_code)
                break
            except requests.RequestException:
                print(d, "network error, retrying")
                time.sleep(10)
        time.sleep(1)
    d += timedelta(days=1)

print("Done:", len(list(out.glob("*.csv"))), "files")