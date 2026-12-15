'''
:author: Snakyboopface-Tori
:date: 2026-12-14
:modified: 2026-12-14

Importing Options from file
'''

# Imports
import customtkinter as tk
import PIL.Image
import typing

from Options import *
from Globals import *

class ImportOptions:
    def __init__(self, settings: dict, title: str= "Import Options", 
                 width: int= 100, height: int= 100, 
                 x: int= 0, y: int= 0, 
                 onImport: list[typing.Callable[[typing.Any], typing.Any], typing.Any]= None):
        self.settings = settings

        self.title = title

        self.width = int(width * self.settings['Popups']['Window_scale']['x'] * 1.15)
        self.height = int(height * self.settings['Popups']['Window_scale']['y'] * 1.15)

        self.x = x
        self.y = y

        self.path = ""

        self.onImport = onImport

        # Root
        self.isRootDrawn = False
        self.root: tk.CTkToplevel = None

        # Entry box
        self.isEntryDrawn = False
        self.entryBox: tk.CTkEntry

        # Buttons
        self.isExplorerButtonDrawn = False
        self.explorerIcon = tk.CTkImage(PIL.Image.open(self.settings["Paths"]["Icons"]["Open_explorer"].replace("//", app_path)))
        self.explorerButton: tk.CTkButton

        self.isImportButtonDrawn = False
        self.importButton: tk.CTkButton

        self.isCancelButtonDrawn = False
        self.cancelButton: tk.CTkButton

    def deleteButton(self, button: tk.CTkButton):
        try:
            button.destroy()
        except:
            return True
        else:
            return False

    def createImportButton(self):
        if self.isImportButtonDrawn:
            self.isImportButtonDrawn = self.deleteButton(self.importButton)
        self.isImportButtonDrawn = True
        return tk.CTkButton(self.root, corner_radius= 10, fg_color= RGBtoHex(*self.settings["Buttons"]["Colour"]), 
                            hover_color= RGBtoHex(*adjustRGBValue(*self.settings["Buttons"]["Colour"], 0.75)),
                            text= "Import", font= ("arial", self.settings["Buttons"]["Text_size"]), command= self.importCommand)

    def createCancelButton(self):
        if self.isCancelButtonDrawn:
            self.isCancelButtonDrawn = self.deleteButton(self.cancelButton)
        self.isCancelButtonDrawn = True
        return tk.CTkButton(self.root, corner_radius= 10, fg_color= RGBtoHex(*self.settings["Buttons"]["Colour"]), 
                            hover_color= RGBtoHex(*adjustRGBValue(*self.settings["Buttons"]["Colour"], 0.75)),
                            text= "Cancel", font= ("arial", self.settings["Buttons"]["Text_size"]), command= self.cancelCommand)
        
    def createExplorerButton(self):
        if self.isExplorerButtonDrawn:
            self.isExplorerButtonDrawn = self.deleteButton(self.explorerButton)
        self.isExplorerButtonDrawn = True
        return tk.CTkButton(self.root, corner_radius= 10, fg_color= RGBtoHex(*self.settings["Buttons"]["Colour"]), 
                            hover_color= RGBtoHex(*adjustRGBValue(*self.settings["Buttons"]["Colour"], 0.75)),
                            image= self.explorerIcon, text= "", command= self.fromExplorer)

    def importCommand(self, *args):
        self.path = self.entryBox.get()
        self.deleteAll()

        print("Import command")
        if self.onImport is not None:
            if len(self.onImport) > 0:
                if len(self.onImport) > 1:
                    self.onImport["callable"](loadJson(self.path), **self.onImport["kwargs"])
                else:
                    self.onImport["callable"](loadJson(self.path))
            else:
                self.onImport()

    def cancelCommand(self, *args):
        self.deleteAll()

    def fromExplorer(self, *args):
        self.path = tk.filedialog.askopenfilename(filetypes= [("json", ".json")], initialdir= app_path, title= "Import Options")
        self.entryBox.delete(0, len(self.entryBox.get()))
        self.entryBox.update()
        self.entryBox.insert(0, self.path)
        self.root.focus_force()

    def deleteEntry(self):
        self.entryBox.destroy()
        self.isEntryDrawn = False

    def createEntryBox(self):
        if self.isEntryDrawn:
            self.deleteEntry()
        self.isEntryDrawn = True
        return tk.CTkEntry(master= self.root, placeholder_text= "Path to file...")

    def deleteAll(self):
        self.root.destroy()
        self.isRootDrawn = False
        self.isEntryDrawn = False

    def update(self, settings: dict= None, title: str= None, width: int= None, height: int= None, x: int= None, y: int= None):
        self.settings = settings or self.settings

        self.title = title or self.title

        if width is not None:
            self.width = int(width * self.settings['Popups']['Window_scale']['x'] * 1.15)
        else:
            self.width = self.width

        if self.height is not None:
            self.height = int(height * self.settings['Popups']['Window_scale']['y'] * 1.15)
        else:
            self.height = self.height

        self.x = x or self.x
        self.y = y or self.y

        self.explorerIcon = tk.CTkImage(PIL.Image.open(self.settings["Paths"]["Icons"]["Open_explorer"].replace("//", app_path)))

    def draw(self):
        if self.root is None:
            self.root = tk.CTkToplevel()
            self.entryBox = self.createEntryBox()
            self.explorerButton = self.createExplorerButton()
            self.importButton = self.createImportButton()
            self.cancelButton = self.createCancelButton()
        elif self.isRootDrawn:
            self.deleteAll()

        self.isRootDrawn = True

        self.root.iconbitmap(self.settings["Paths"]["Icons"]["Window"].replace("//", app_path))
        self.root.title(self.title)
        geometry = f"{int(self.width)}x{int(self.height)}+{self.x}+{self.y}"
        self.root.geometry(geometry)

        self.entryBox.configure(fg_color= RGBtoHex(*self.settings["Option_editor"]["Box"]["Foreground_colour"]),
                         border_width= self.settings["Option_editor"]["Box"]["Border_width"], 
                         border_color= RGBtoHex(*self.settings["Option_editor"]["Box"]["Border_colour"]), 
                         font= ("TkFixedFont", int(self.settings["Option_editor"]["Text"]["Size"] // 1.5)))

        self.entryBox.place_configure(in_= self.root, anchor= "center", relx= 0.43, rely= 0.4, relwidth= 0.8, relheight= 0.25)

        # Place buttons
        self.explorerButton.place_configure(in_= self.entryBox, anchor= "nw",
                                            relheight= 1 * self.settings["Buttons"]["Scale"], 
                                            relwidth= 0.18 * self.settings["Buttons"]["Scale"], 
                                            relx= 1, rely=0)

        self.importButton.place_configure(in_= self.root, anchor= "se", 
                                          relwidth= 0.4 * self.settings["Buttons"]["Scale"], 
                                          relheight= 0.25 * self.settings["Buttons"]["Scale"], 
                                          relx=0.49, rely= 0.95) 

        self.cancelButton.place_configure(in_= self.root, anchor= "sw", 
                                          relwidth= 0.4  * self.settings["Buttons"]["Scale"], 
                                          relheight= 0.25 * self.settings["Buttons"]["Scale"], 
                                          relx=0.51, rely= 0.95)
        



if __name__ == "__main__":
    pass