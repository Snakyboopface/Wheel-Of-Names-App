import os

global app_path
global settings_path_save
global default_settings

'''Current working app directory'''
app_path: str = os.path.dirname(os.path.realpath(__file__))

settings_path_save = f"{app_path}\\settings_path.txt"

'''Default settings'''
default_settings = {
    "Background_colour": [0, 167, 167],
    "Prompt_remove_option": True,
    "Auto_remove_option": False,
    "Spin": {
        "Duration": 40,
        "Randomness_scale": 1.5,
        "Speed_scale": 2
    },
    "Buttons": {
        "Text_size": 20,
        "Scale": 1,
        "Height": 3,
        "Width": 15,
        "Colour": [4, 115, 0]
    },
    "Option_editor": {
        "Box": {
            "Border_width": 3,
            "Border_colour": [100, 100, 100],
            "Foreground_colour": [125, 125, 125]
        },
        "Label": {
            "Text": "Options:",
            "Size": 30,
            "Colour": [200, 200, 200]
        },
        "Text": {
            "Size": 25,
            "Colour": [200, 200, 200]
        }
    },
    "Wheel": {
        "Radius": 500,
        "Scale": 1,
        "Shift_x": 500,
        "Shift_y": 100,
        "Text": {
            "Size": 50,
            "Colour": [5, 5, 5],
            "Radius_scale": 1.2 
        }
    },
    "Pointer": {
        "Colour": [112, 41, 99],
        "Relative_coordinates": {
            "Point_1": {
                "x": 1.01,
                "y": 1
            },
            "Point_2": {
                "x": 1.051,
                "y": 1.08
            },
            "Point_3": {
                "x": 1.051,
                "y": 1.08
            }
        },
        "Outline": {
            "Scale": 1.25,
            "Shift_x": 0.99501
        }
    },
    "Hotkeys": {
        "Spin": "space",
        "Reload": "r"
    },
    "Auto_updates": {
        "When_not_focused": False,
        "Main": 150,
        "Wheel_spin": 30
    },
    "Popups": {
        "Window_scale": {
            "x": 1.15,
            "y": 1
        }
    },
    "Paths": {
        "Options": "//\\Data\\Wheel_Options.json",
        "Output": "//\\Wheel_Result.txt",
        "Icons": {
            "Window": "//\\Icon\\Wheel_Of_Names_Icon.ico",
            "Open_explorer": "//\\Icon\\Windows_10_File_Explorer_icon.png",
            "Import": "//\\Icon\\Import_Icon.png"
        } 
    }
}

'''Default text dir'''
default_text_dir = {
    "MainWindow": {
        "Title": "Spin Wheel",
        "SpinButton": "Spin",
        "OptionsBoxLabel": "Options"
    },

    "PromptRemove": {
        "Title": "Remove?",
        "Text": "Would you like to remove: '{option}'?",
        "YesButton": "Yes",
        "NoButton": "No"
    },

    "ImportOptions": {
        "Popup": {
            "Title": "Import Options",
            "YesButton": "Import",
            "NoButton": "Cancel",
            "TempText": "Path to file..."
        },
        "FileDialog": {
            "Title": "Import Options"
        }
    },

    "PromptForSettings": {
        "BoolBox": {
            "Title": "Something went wrong",
            "Text": "Failed to load settings.\nContinue to Load your own settings or let the app create a new settings file?",
            "YesButton": "Load",
            "NoButton": "Default"
        },
        "FileDialog": {
            "Title": "Load Settings"
        }
    }
}