from datetime import datetime, timedelta
import json
import os
 
DB_FILE = "sleep_records.json"
 
 

 
def load_db():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            return json.load(f)
    return {"sleep_records": []}
 
 
def save_db(db):
    with open(DB_FILE, "w") as f:
        json.dump(db, f, indent=2)
 
 
 
def save_sleep_record(name, age, bedtime, wake_time, hours_slept, minutes_slept, recommended, quality):
    db = load_db()
 
    record = {
        "id": len(db["sleep_records"]) + 1,
        "name": name,
        "age": age,
        "bedtime": bedtime,
        "wake_time": wake_time,
        "hours_slept": hours_slept,
        "minutes_slept": minutes_slept,
        "recommended_hours": recommended,
        "quality": quality,
        "date_recorded": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
 
    db["sleep_records"].append(record)
    save_db(db)
    print(f"\n[DATABASE] Sleep record saved for {name}!")
    return record
 
 

 
def get_all_records():
    db = load_db()
    return db["sleep_records"]
 
 

 
def get_records_by_name(name):
    db = load_db()
    return [r for r in db["sleep_records"] if r["name"].lower() == name.lower()]
 
 

 
def delete_record(record_id):
    db = load_db()
    db["sleep_records"] = [r for r in db["sleep_records"] if r["id"] != record_id]
    save_db(db)
    print(f"[DATABASE] Record {record_id} deleted.")
 
 

 
def print_all_records():
    records = get_all_records()
    if not records:
        print("[DATABASE] No records found.")
        return
    print("\n[DATABASE] All Sleep Records:")
    print("=" * 50)
    for r in records:
        print(f"ID: {r['id']} | Name: {r['name']} | Age: {r['age']}")
        print(f"  Bedtime: {r['bedtime']} | Wake: {r['wake_time']}")
        print(f"  Slept: {r['hours_slept']}h {r['minutes_slept']}m | Recommended: {r['recommended_hours']}h")
        print(f"  Quality: {r['quality']} | Recorded: {r['date_recorded']}")
        print("-" * 50)
 