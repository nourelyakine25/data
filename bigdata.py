import requests
import pandas as pd

# رابط API 
url = "https://api.thingspeak.com/channels/9/feeds.json?results=2000"

try:
    response = requests.get(url)
    response.raise_for_status()  # التأكد من نجاح الطلب

    data = response.json()

    # التأكد أن البيانات موجودة
    if "feeds" not in data:
        print("No data found in API response.")
        exit()

    feeds = data["feeds"]

    iot_data = []
     الداتا 
    for entry in feeds:
        entry_id = entry.get("entry_id", None)
        timestamp = entry.get("created_at", None)
        field1 = entry.get("field1", None)
        field2 = entry.get("field2", None)
        field3 = entry.get("field3", None)
        field4 = entry.get("field4", None)

        iot_data.append([
            entry_id,
            timestamp,
            field1,
            field2,
            field3,
            field4
        ])

    # إنشاء DataFrame
    df = pd.DataFrame(iot_data, columns=[
        "Entry_ID",
        "Timestamp",
        "Field1",
        "Field2",
        "Field3",
        "Field4"
    ])

    # حذف الأعمدة الفارغة بالكامل (لو لم تكن موجودة في القناة)
    df.dropna(axis=1, how="all", inplace=True)

    # حفظ الملف
    df.to_csv("C:/Users/topaz sajad/Desktop/iot_sensor_data.csv", index=False)

    print("=====================================")
    print("IoT Data Scraping Completed Successfully!")
    print(f"Total records collected: {len(df)}")
    print("File saved as: iot_sensor_data.csv")
    print("=====================================")

except requests.exceptions.RequestException as e:
    print("Error while connecting to API:")
    print(e)
