'''
:author: Snakyboopface-Tori
:date: 2026-12-15
:modified: 2026-01-01
'''

import customtkinter as tk
import typing

from GlobalVariables import *
from GlobalFunctions import *

class boolBox:
    '''
    Boolean box object
    '''
    def __init__(self, settings:dict, title:str= "BoolBox", 
                 text:str = "",  wrap_buffer:int= -20, format_map:dict[str, typing.Any]= None, yes:str = "Yes", no:str = "No", 
                 width:int= 100, height:int= 100, x:int= 0, y:int= 0, closeOnClick= True,
                 onNo:typing.Union[typing.Callable[[typing.Any], typing.Any], None]= [None, None], 
                 onYes:typing.Union[typing.Callable[[typing.Any], typing.Any], None]= [None, None],
                 onClose: typing.Union[typing.Callable[[typing.Any], typing.Any], None]= [None, None]):
        
        self.settings = settings
        self.title = title

        self.yesButtonColour = self.settings["Buttons"]["Colour"]
        self.noButtonColour = self.settings["Buttons"]["Colour"]

        self.format_map = format_map

        if format_map is not None:
            self.text = self.__formatText(text)
        else:
            self.text = text

        self.wrap_buffer = wrap_buffer

        self.yes = yes
        self.no = no

        self.base_width = width
        self.base_height = height
        self.width = int(self.base_width * self.settings["Popups"]["Window_scale"]["x"])
        self.height = int(self.base_height * self.settings["Popups"]["Window_scale"]["y"])
        self.x = x
        self.y = y

        self.closeOnClick = closeOnClick
        self.onNo = onNo
        self.onYes = onYes
        self.onClose = onClose

        self.lastClicked = None

        self.isRootDrawn = False
        self.root = tk.CTkToplevel()
        self.root.withdraw()

    def newRoot(self):
        if self.isRootDrawn:
            self.destroy()
        self.isRootDrawn = False
        self.root = tk.CTkToplevel()
        self.root.withdraw()

    def destroy(self):
        self.root.destroy()
        self.isRootDrawn = False

    def update(self, settings: dict= None, title:str= "BoolBox", 
               text:str = "", format_map:dict[str, typing.Any]= None, yes:str = "Yes", no:str = "No", 
               width:int= None, height:int= None, x:int= None, y:int= None, closeOnClick= True, 
               onNo: typing.Union[typing.Callable[[typing.Any], typing.Any], None]= [None, None], 
               onYes: typing.Union[typing.Callable[[typing.Any], typing.Any], None]= [None, None],
               onClose: typing.Union[typing.Callable[[typing.Any], typing.Any], None]= ["destroy", None]):
        
        self.settings = settings or self.settings
        self.title = title

        self.yesButtonColour = self.settings["Buttons"]["Colour"]
        self.noButtonColour = self.settings["Buttons"]["Colour"]

        self.format_map = format_map or self.format_map

        if self.format_map is not None:
            self.text = self.__formatText(text or self.text)
        else:
            self.text = text or self.text

        self.no = no or self.no
        self.yes = yes or self.yes
        if width is not None:
            self.base_width = width

        self.width = int(self.base_width * self.settings["Popups"]["Window_scale"]["x"])

        if height is not None:
            self.base_height = height
            self.height = int(self.base_height * self.settings["Popups"]["Window_scale"]["y"])

        self.x = x or self.x
        self.y = y or self.y
        self.closeOnClick = closeOnClick or self.closeOnClick
        self.onNo = onNo or self.onNo
        self.onYes = onYes or self.onYes
        self.onClose = onClose or self.onClose

        if self.isRootDrawn:
            self.newRoot()
            self.draw()

    def __formatText(self, text: str):
        formatted_text = text
        for k in list(self.format_map.keys()):
            formatted_text = formatted_text.replace("{" + k + "}", self.format_map[k])
        return formatted_text

    def onCloseCommand(self):
        self.lastClicked = "close"
        if self.onClose[0] is not None:
            if self.onClose[0] == "destroy":
                self.destroy()
            else:
                if len(self.onClose) > 1:
                    self.onClose[0](*self.onClose[1])
                else:
                    self.onClose[0]()
        if self.closeOnClick:
            try:
                self.destroy()
            except:
                pass
        return False

    def noCommand(self):
        self.lastClicked = "no"
        if self.onNo[0] is not None:
            if len(self.onNo) > 1:
                self.onNo[0](*self.onNo[1])
            else:
                self.onNo[0]()
        if self.closeOnClick:
            try:
                self.destroy()
            except:
                pass
        return False

    def yesCommand(self):
        self.lastClicked = "yes"
        if self.onYes[0] is not None:
            if len(self.onYes) > 1:
                self.onYes(*self.onYes[1])
            else:
                self.onYes[0]()
        if self.closeOnClick:
            try:
                self.destroy()
            except:
                pass
        return True

    def draw(self):
        self.update()

        if not self.isRootDrawn:
            self.newRoot()
        self.root.deiconify()
        self.isRootDrawn = True

        self.root.iconbitmap(self.settings["Paths"]["Icons"]["Window"].replace("//", app_path))

        self.root.wm_title(self.title)
        self.label = tk.CTkLabel(self.root, text= self.text, 
                                 font= ("arial", self.settings["Buttons"]["Text_size"] + 5), 
                                 wraplength= self.root.winfo_width()+self.wrap_buffer)
        self.label.pack()

        self.root.protocol("WM_DELETE_WINDOW", self.onCloseCommand)

        self.yes_button = tk.CTkButton(self.root, text= self.yes, 
                                       font= ("arial", self.settings["Buttons"]["Text_size"]), 
                                       command= self.yesCommand, fg_color= rgbToHex(*self.yesButtonColour),
                                       hover_color= rgbToHex(*adjustRGBValue(*self.yesButtonColour, 0.75)))
        self.yes_button.place_configure(in_= self.root, anchor= "e", relx= 0.5, rely= 0.85, relwidth= 0.4)

        self.no_button = tk.CTkButton(self.root,  text= self.no, 
                                      font= ("arial", self.settings["Buttons"]["Text_size"]), 
                                      command= self.noCommand, fg_color= rgbToHex(*self.noButtonColour),
                                      hover_color= rgbToHex(*adjustRGBValue(*self.noButtonColour, 0.75)))
        self.no_button.place_configure(in_= self.root, anchor= "w", relx= 0.5, rely= 0.85, relwidth= 0.4)

        geometry = f"{self.width}x{self.height}+{self.x}+{self.y}"
        self.root.geometry(geometry)

        self.no_button._on_release(self.noCommand)
        self.yes_button._on_release(self.yesCommand)
 
