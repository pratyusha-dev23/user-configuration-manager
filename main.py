test_settings = {'Anushka': 'oct', 'rai': 'july', 'sudipa': 'march'}
def add_setting(settings, new_settings):
    key, value = new_settings
    key = key.lower()
    value = value.lower()
    if key in settings:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    settings[key] = value
    return f"Setting '{key}' added with value '{value}' successfully!"
def update_setting(settings, new_settings):
    key, value = new_settings
    key = key.lower()
    value = value.lower()
    if key not in settings:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."
    settings[key] = value
    return f"Setting '{key}' updated to '{value}' successfully!"
def delete_setting(settings, key):
    key = key.lower()
    if key not in settings:
        return "Setting not found!"
    del settings[key]
    return f"Setting '{key}' deleted successfully!"
def view_settings(settings):
    if not settings:
        return "No settings available."
    result = "Current User Settings:\n"
    for k, v in settings.items():
        result += f"{k.capitalize()}: {v}\n"
    return result
# --- Test Code ---
print("--- Initial Settings ---")
print(view_settings(test_settings))

print("\n--- Test add_setting ---")
print(add_setting(test_settings, ("Priya", "May")))
print(add_setting(test_settings, ("Anushka", "Dec")))  # already exists
print(view_settings(test_settings))

print("\n--- Test update_setting ---")
print(update_setting(test_settings, ("rai", "August")))
print(update_setting(test_settings, ("Rohan", "Jan")))  # does not exist
print(view_settings(test_settings))

print("\n--- Test delete_setting ---")
print(delete_setting(test_settings, "sudipa"))
print(delete_setting(test_settings, "sudipa"))  # already deleted
print(view_settings(test_settings))

print("\n--- Test view_settings with empty dict ---")
empty_settings = {}
print(view_settings(empty_settings))
print(add_setting(empty_settings, ("Test", "June")))
print(view_settings(empty_settings))

def main():
    print("\n===== USER CONFIGURATION MANAGER =====")
    print("1. Add a setting")
    print("2. Update a setting")
    print("3. Delete a setting")
    print("4. View all settings")
    print("5. Exit")

    choice = input("Enter your choice: ")
    print("You selected:", choice)


main()
