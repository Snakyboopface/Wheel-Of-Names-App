'''
:author: Snakyboopface-Tori
:date: 2026-12-17
:modified: 2026-12-17

Settings editor for Wheel_Of_Names_app
'''

import customtkinter as tk
import random
import math
import screeninfo
import PIL.Image
import PIL.ImageOps
import typing

from GlobalVariables import *
from GlobalFunctions import *
from Options import *
from BoolBox import *
import Import_Options

global default_settings_path
global current_settings_path
default_settings_path = f"{app_path}\\Data\\Wheel_Settings.json"
current_settings_path = [readFromFile(settings_path_save).replace("//", app_path)]

def loadSettings(root: tk.CTk, settings_path: str= None) -> dict:
    current_settings_path[0] = settings_path or readFromFile(settings_path_save.replace("//", app_path)).replace("//", app_path)
    cur_settings_path = current_settings_path[0].replace("//", app_path)
    settings = default_settings
    # Checks if settings exist
    if os.path.isfile(cur_settings_path):
        settings = loadJson(cur_settings_path)
    else:
        # If settings path doesn't exist
        cur_settings_path = promptForNewSettings(root)
        settings = loadSettings(root, settings_path= cur_settings_path)
        current_settings_path[0] = cur_settings_path
    return settings

def promptForNewSettings(root: tk.CTk):
    settings = default_settings
    root.iconbitmap(settings["Paths"]["Icons"]["Window"].replace("//", app_path))

    # Prompt user for new settings location
    message = boolBox(settings, "Something went wrong", "Failed to load settings.\nContinue to Load your own settings or let the app create a new settings file?",
                      wrap_buffer= 100, width= 275, height= 200, x= int(root.winfo_screenwidth() // 2), y= int(root.winfo_screenheight() // 2),
                      yes= "Load", no= "Default", onNo= [saveJson, [current_settings_path[0].replace("//", app_path), default_settings]],
                      onClose= [closeApp, [root]])

    message.draw()
    root.wait_window(message.root)
    new_settings_path= None

    if message.lastClicked == "yes":
        message.destroy()
        get_settings_path= tk.filedialog.askopenfilename(filetypes= [("json", ".json")], title= "Load settings", 
                                                        initialdir= app_path)
        if os.path.exists(get_settings_path):
            if os.path.isfile(get_settings_path):
                new_settings_path = get_settings_path
            elif os.path.isdir(get_settings_path):
                new_settings_path = f"{get_settings_path}\\Wheel_settings.json"
        else:
            new_settings_path = promptForNewSettings(root)

        if new_settings_path == default_settings_path:
            new_settings_path = default_settings_path
        new_settings_path = new_settings_path.replace(app_path, "//")
        writeToFile(f"{app_path}\\settings_path.txt", new_settings_path)
    else:
        message.destroy()
        new_settings_path = default_settings_path.replace(app_path, "//")
        print(new_settings_path, "new_settings_path", app_path, "app_path")
        writeToFile(f"{app_path}\\settings_path.txt", new_settings_path)

    return new_settings_path

class SettingEditorWidget:
    def __init__(self, root: tk.CTk, widget: tk.CTkBaseClass, settings: dict):
        self.root = root
        self.widget = widget
        self.settings = settings
        self.settingKey = ""


class SettingsEditor:
    def __init__(self, settings_path, title: str= "Settings"):

        self.isRootDrawn = False
        self.root = tk.CTkToplevel()
        self.root.withdraw()

        self.settings_path = settings_path
        self.settings = loadSettings(self.root, settings_path)

        self.tabs_dict = []
        self.tabview: tk.CTkTabview

        self.applyButton: tk.CTkButton

        self.settingEditingWidgets = []

        self.title = title

    def createTabs(self, tabs: list[str]):
        tabs_dict = {}
        tabview = tk.CTkTabview(master= self.root, corner_radius= 10, border_width= 4)
        for t in tabs:
            tabs_dict.update({t: tabview.add(t)})

        tabview.set(tabs[0])
        return tabview, tabs_dict

    def newRoot(self):
        if self.isRootDrawn:
            self.destroy()
        self.isRootDrawn = False
        self.root = tk.CTkToplevel()
        self.root.withdraw()

    def destroy(self):
        self.root.destroy()
        self.isRootDrawn = False

    def applySettings(self):
        saveJson(self.settings_path, self.settings)

    def draw(self):
        if not self.isRootDrawn:
            self.newRoot()
        self.root.deiconify()
        self.root.update()
        self.isRootDrawn = True
        self.root.iconbitmap(self.settings["Paths"]["Icons"]["Window"].replace("//", app_path))
        
        self.root.wm_title(self.title)

        self.tabview, self.tabs_dict= self.createTabs(["General", "Advanced"])
        self.tabview.place_configure(in_= self.root, relwidth= 1, relheight= 1)


if __name__ == "__main__":
    editor = SettingsEditor(default_settings_path)
    editor.draw()
    editor.root.mainloop()