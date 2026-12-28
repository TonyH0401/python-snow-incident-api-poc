from src.snow_inc import get_incident

if __name__ == "__main__":
    inc_sys_id = "608d2e9d97f09310781cb12de053af76"
    incident = get_incident(inc_sys_id)

    print("Number:", incident["number"])
    print("Short description:", incident["short_description"])
    print("Description:", incident["description"])
    print("State:", incident["state"])
