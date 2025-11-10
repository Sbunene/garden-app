def get_season_advice(season):
    """Returns gardening advice based on the season"""
    if season == "summer":
        return "Water your plants regularly and provide some shade.\n"
    elif season == "winter":
        return "Protect your plants from frost with covers.\n"
    else:
        return "No advice for this season.\n"

def get_plant_advice(plant_type):
    """Returns gardening advice based on plant type"""
    if plant_type == "flower":
        return "Use fertiliser to encourage blooms."
    elif plant_type == "vegetable":
        return "Keep an eye out for pests!"
    else:
        return "No advice for this type of plant."

def main():
    """Main function to run the gardening advice program"""
    # Get user input
    season = input("Enter the season (summer/winter): ")
    plant_type = input("Enter plant type (flower/vegetable): ")
    
    # Get advice from functions
    season_advice = get_season_advice(season)
    plant_advice = get_plant_advice(plant_type)
    
    # Combine and display advice
    advice = season_advice + plant_advice
    print(advice)

# Run the program
if __name__ == "__main__":
    main()