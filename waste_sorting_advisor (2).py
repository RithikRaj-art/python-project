# Smart Waste Sorting Advisor
# Course: DEX2013 Programming for Engineers


def show_welcome():
    print("========================================")
    print("   SMART WASTE SORTING ADVISOR SYSTEM   ")
    print("========================================")
    print("This program helps you sort waste items")
    print("into Compostable, Recyclable, or General Waste.")
    print("----------------------------------------")


def classify_waste(item, waste_data):
    item = item.lower()

    if item in waste_data["Compostable"]:
        return "Compostable", "Suitable for compost bin."
    elif item in waste_data["Recyclable"]:
        return "Recyclable", "Rinse before recycling."
    elif item in waste_data["General Waste"]:
        return "General Waste", "Dispose in general waste bin."
    else:
        return "Unknown", "Item not recognized. Please check local guidelines."


def display_summary(counts, total_items):
    print("\n========== SUMMARY REPORT ==========")
    print(f"Total items entered: {total_items}")

    for category in counts:
        percentage = (counts[category] / total_items) * 100 if total_items > 0 else 0
        print(f"{category}: {counts[category]} item(s) ({percentage:.2f}%)")

    print("====================================")


def main():
    show_welcome()

    waste_data = {
        "Compostable": ["banana peel", "food scraps", "vegetable waste", "eggshell"],
        "Recyclable": ["plastic bottle", "glass jar", "paper", "aluminium can"],
        "General Waste": ["tissue", "diaper", "styrofoam", "broken glass"]
    }

    waste_count = {
        "Compostable": 0,
        "Recyclable": 0,
        "General Waste": 0,
        "Unknown": 0
    }

    total_items = 0

    while True:
        item = input("\nEnter a waste item (or type 'exit' to finish): ").strip()

        if item.lower() == "exit":
            break

        category, message = classify_waste(item, waste_data)
        print(f"→ {item.title()} → {category} ({message})")

        waste_count[category] += 1
        total_items += 1

    display_summary(waste_count, total_items)

    print("\nThank you for using the Smart Waste Sorting Advisor!")
    print("Let’s protect the environment together 🌱")


# Run program
main()
