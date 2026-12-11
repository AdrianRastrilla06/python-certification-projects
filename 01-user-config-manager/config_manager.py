def add_setting(settings, setting):
    key, value = setting
    key = key.lower()
    value = value.lower()

    if key in settings:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."    
    else:
        settings[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!"

def update_setting(settings,setting):
    key, value = setting
    key = key.lower()
    value = value.lower()

    if key in settings:
        settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"    
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

def delete_setting (settings, key):
    key = key.lower()

    if key in settings:
        del settings[key]
        return f"Setting '{key}' deleted successfully!"    
    else:
        return f"Setting not found!"

def view_settings(settings):

    if not settings:
        return f"No settings available."
    else:
        result = "Current User Settings:\n"
        for key, value in settings.items():
            result += f'{key.capitalize()}: {value}\n'
        return  result

test_settings = {
    'theme' : 'dark',
    'lenguage' : 'English',
    'name' : 'Paco',
    'surname' : 'Porras',
    'time_format' : '24'
}

add_setting({'theme': 'light', 'language': 'English'}, ('THEME', 'dark'))
update_setting(test_settings, {'lenguage' : 'Spanish'})
delete_setting(test_settings, 'surname')
view_settings(test_settings)
