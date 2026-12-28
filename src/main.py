from src.snow_inc import get_incident

if __name__ == "__main__":
    incident = get_incident("608d2e9d97f09310781cb12de053af76")

    print("Number:", incident["number"])
    print("Short description:", incident["short_description"])
    print("Description:", incident["description"])
    print("State:", incident["state"])
