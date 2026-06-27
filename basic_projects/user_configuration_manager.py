# 1. Create a dictionary named test_settings with some initial values
test_settings = {
    'theme': 'light',
    'notifications': 'enabled'
}

# Define add_setting with two parameters
def add_setting(settings_dict, key_val_tuple):
    # Convert key and value to lowercase
    key = key_val_tuple[0].lower()
    value = key_val_tuple[1].lower()
    
    # Check if key already exists
    if key in settings_dict:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    
    #  Add key-value pair and return success message
    settings_dict[key] = value
    return f"Setting '{key}' added with value '{value}' successfully!"


#  Define update_setting with two parameters
def update_setting(settings_dict, key_val_tuple):
    # Converting key and value to lowercase
    key = key_val_tuple[0].lower()
    value = key_val_tuple[1].lower()
    
    #  Check if key exists, update and return success
    if key in settings_dict:
        settings_dict[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    
    # Return error if key doesn't exist
    return f"Setting '{key}' does not exist! Cannot update a non-existing setting."


# Define delete_setting with two parameters
def delete_setting(settings_dict, key):
    #Convert key to lowercase
    key = key.lower()
    
    # Check if key exists, remove and return success
    if key in settings_dict:
        del settings_dict[key]
        return f"Setting '{key}' deleted successfully!"
    
    # 20Return error if key doesn't exist
    return "Setting not found!"


# Define view_settings with one parameter
def view_settings(settings_dict):
    # Return message if empty
    if not settings_dict:
        return "No settings available."
    
    # Format settings, capitalize keys, and ensure it ends with a newline
    output = "Current User Settings:\n"
    for key, value in settings_dict.items():
        output += f"{key.capitalize()}: {value}\n"
        
    return output

# --- TESTING THE SETTINGS SYSTEM ---

print("--- 1. Initial State ---")
# Check the default view
print(view_settings(test_settings))


print("--- 2. Testing 'add_setting' ---")
# Try adding a brand new setting (case-insensitive test)
print(add_setting(test_settings, ('VOLUME', 'high')))

# Try adding a setting that already exists
print(add_setting(test_settings, ('theme', 'dark')))
print()


print("--- 3. Testing 'update_setting' ---")
# Update an existing setting
print(update_setting(test_settings, ('THEME', 'dark')))

# Try updating a setting that doesn't exist
print(update_setting(test_settings, ('brightness', 'medium')))
print()


print("--- 4. Current State After Updates ---")
# View the dictionary to make sure everything changed correctly
print(view_settings(test_settings))


print("--- 5. Testing 'delete_setting' ---")
# Delete a setting
print(delete_setting(test_settings, 'Notifications'))

# Try deleting something that isn't there
print(delete_setting(test_settings, 'brightness'))
print()


print("--- 6. Final State ---")
# Final look at the remaining settings
print(view_settings(test_settings))