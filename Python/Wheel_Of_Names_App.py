'''
:author: Snakyboopface-Tori
:date: 2026-11-19
:modified: 2026-12-14

Wheel of names game.
'''

# Imports
import customtkinter as tk
import random
import math
import screeninfo
import PIL.Image
import PIL.ImageOps
import typing

from Globals import *

from Options import *
import Import_Options


def rgbToHex(r= 255, g= 255, b= 255):
    '''
    Convert RGB values to HEX
    '''
    return "#%02x%02x%02x" % (r, g, b)

def randomRGB(min_r: int= 70, min_g: int= 70, min_b:int= 70, max_r:int= 255, max_b= 255, max_g= 255):
    '''
    Generate random RGB valye
    '''
    r = random.randint(min_r, max_r)
    g = random.randint(min_g, max_b)
    b = random.randint(min_b, max_g)
    return rgbToHex(r, g, b)

def setOptions(newOptions, oldOptions: Options= None, start_angle: int= None, end_angle: int= None) -> Options:
    '''
    Used for updating Options.
    '''
    tempOptions = Options().__new__(Options)
    tempOptions.clear()
    #print(newOptions, "options in setOptions")

    if type(newOptions) == list:
        # If options input is a list object, create Options object from list
        start_angle = start_angle or 0 # Set start angle
        end_angle = end_angle or start_angle # Set end angle

        if oldOptions is None:
            oldOptions 

        # loop through new options and add them to tempOptions
        for o in range(len(newOptions)):
            start_angle = (o * (360 / len(newOptions)))
            end_angle = (start_angle + (360 / len(newOptions)))

            # If the option already exists, use its colour, otherwise use random colour
            if oldOptions is not None:
                if oldOptions.containsName(newOptions[o]):
                    colour = oldOptions.getFromName(newOptions[o]).colour_hex
                else:
                    colour = randomRGB()
            else:
                colour = randomRGB()

            op = Option(newOptions[o], angle_range= {"max": end_angle, "min": start_angle}, colour= colour)

            # If the option not already in tempOptions, append it to the end of tempOptions
            if not tempOptions.containsName(op):
                tempOptions.append(op)

            #print(newOptions[o], "options[o] in setOptions")

    elif type(newOptions) == dict:
        # If options input is a dict object, use Options object fromDict function
        tempOptions = tempOptions.fromDict(newOptions)
    elif newOptions.__class__ == Options:
        # If options input is a Options object, just use it
        tempOptions = newOptions
    else:
        raise TypeError(f"options must be a dict or list not: {newOptions.__class__}")
    #print(len(options), len(tempOptions), "len(options), len(tempOptions)")
    return tempOptions

def relativeOffset(offset: float | int, scale: float | int) -> float:
    return (offset / scale)

class boolBox:
    '''
    Boolean box object
    '''
    def __init__(self, settings:dict, title:str= "BoolBox", 
                 text:str = "", format_map:dict[str, typing.Any]= None, yes:str = "Yes", no:str = "No", 
                 width:int= 100, height:int= 100, x:int= 0, y:int= 0, closeOnClick= True, 
                 onNo:typing.Union[typing.Callable[[typing.Any], typing.Any], None]= [None, None], 
                 onYes:typing.Union[typing.Callable[[typing.Any], typing.Any], None]= [None, None]):
        
        self.options = options
        self.settings = settings
        self.title = title

        self.format_map = format_map

        if format_map is not None:
            self.text = self.__formatText(text)
        else:
            self.text = text


        self.yes = yes
        self.no = no

        self.width = int(width * self.settings["Popups"]["Window_scale"]["x"])
        self.height = int(height * self.settings["Popups"]["Window_scale"]["y"])
        self.x = x
        self.y = y

        self.closeOnClick = closeOnClick
        self.onNo = onNo
        self.onYes = onYes

        self.lastClicked = None

        self.root = tk.CTkToplevel

    def update(self, settings: dict= None, title:str= "BoolBox", 
               text:str = "", format_map:dict[str, typing.Any]= None, yes:str = "Yes", no:str = "No", 
               width:int= None, height:int= None, x:int= None, y:int= None, closeOnClick= True, 
               onNo: typing.Union[typing.Callable[[typing.Any], typing.Any], None]= [None, None], 
               onYes: typing.Union[typing.Callable[[typing.Any], typing.Any], None]= [None, None]):
        
        self.settings = settings or self.settings
        self.title = title

        self.format_map = format_map or self.format_map

        self.text = self.__formatText(text or self.text)

        self.no = no or self.no
        self.yes = yes or self.yes
        if width is not None:
            self.width = int(width * self.settings["Popups"]["Window_scale"]["x"])
        else: 
            self.width = self.width

        if height is not None:
            self.height = int(height * self.settings["Popups"]["Window_scale"]["y"])
        else:
            self.height = self.height

        self.x = x or self.x
        self.y = y or self.y
        self.closeOnClick = closeOnClick or self.closeOnClick
        self.onNo = onNo or self.onNo
        self.onYes = onYes or self.onYes

        try:
            self.root.destroy()
        except:
            pass
        else:
            self.draw()

    def __formatText(self, text: str):
        formatted_text = text
        for k in list(self.format_map.keys):
            formatted_text = formatted_text.replace("{" + k + "}", self.format_map[k])
        return formatted_text

    def noCommand(self):
        self.lastClicked = "no"
        if self.onNo[0] is not None:
            if len(self.onNo) > 1:
                self.onNo(*self.onNo[1])
            else:
                self.onNo[0]()
        if self.closeOnClick:
            self.root.destroy()
        return False

    def yesCommand(self):
        self.lastClicked = "yes"
        if self.onYes[0] is not None:
            if len(self.onYes) > 1:
                self.onYes(*self.onYes[1])
            else:
                self.onYes[0]()
        if self.closeOnClick:
            self.root.destroy()
        return True

    def draw(self):
        self.root = self.root()

        self.root.iconbitmap(self.settings["Paths"]["Icons"]["Window"].replace("//", app_path))

        self.root.wm_title(self.title)
        self.label = tk.CTkLabel(self.root, text= self.text, 
                                 font= ("arial", self.settings["Buttons"]["Text_size"] + 5), 
                                 wraplength= self.root.winfo_width()-20)
        self.label.pack()

        self.yes_button = tk.CTkButton(self.root, text= self.yes, 
                                       font= ("arial", self.settings["Buttons"]["Text_size"]), 
                                       command= self.yesCommand, fg_color= rgbToHex(*self.settings["Buttons"]["Colour"]),
                                       hover_color= RGBtoHex(*adjustRGBValue(*self.settings["Buttons"]["Colour"], 0.75)))
        self.yes_button.place_configure(in_= self.root, anchor= "e", relx= 0.5, rely= 0.85, relwidth= 0.4)

        self.no_button = tk.CTkButton(self.root,  text= self.no, 
                                      font= ("arial", self.settings["Buttons"]["Text_size"]), 
                                      command= self.noCommand, fg_color= rgbToHex(*self.settings["Buttons"]["Colour"]),
                                      hover_color= RGBtoHex(*adjustRGBValue(*self.settings["Buttons"]["Colour"], 0.75)))
        self.no_button.place_configure(in_= self.root, anchor= "w", relx= 0.5, rely= 0.85, relwidth= 0.4)

        geometry = f"{self.width}x{self.height}+{self.x}+{self.y}"
        self.root.geometry(geometry)

        self.no_button._on_release(self.noCommand)
        self.yes_button._on_release(self.yesCommand)
        
class Pointer:
    '''
    Pointer object.
    '''
    def __init__(self, root: tk.CTk, canvas: tk.CTkCanvas, options: Options, settings: dict, wheel_radius: int):
        self.root = root
        self.canvas = canvas
        self.options = options
        self.settings = settings

        self.pointer_index = None

        self.position = wheel_radius

        self.shiftx = 0
        self.shifty = 0

    def update(self, root: tk.CTk= None, canvas: tk.CTkCanvas= None, options: Options= None, settings: dict= None, wheel_radius: int= None, **kwargs):
        self.root = root or self.root
        self.canvas = canvas or self.canvas
        self.options = options or self.options
        self.settings = settings or self.settings
        self.position = wheel_radius or self.position

        if len(kwargs) > 0:
            for k in kwargs:
                try:
                    self.__getattribute__(k)
                except:
                    continue
                else:
                    self.__setattr__(k, kwargs[k])

    def draw(self):
        '''
        Draw pointer
        '''
        self.canvas.delete("pointer")
        
        center_x = (self.position) * (self.settings["Wheel"]["Scale"]) + (screen_width // 2)
        center_y = (screen_height // 2)

        # Shift center
        shift_x = self.shiftx + self.settings["Wheel"]["Shift_x"]
        shift_y = self.shifty + self.settings["Wheel"]["Shift_y"]
        #center_x = screen_width / 2

        rel_coords = self.settings["Pointer"]["Relative_coordinates"]
        
        relx1 = rel_coords["Point_1"]["x"]
        rely1 = rel_coords["Point_1"]["y"]

        relx2 = rel_coords["Point_2"]["x"]
        rely2 = rel_coords["Point_2"]["y"]

        relx3 = rel_coords["Point_3"]["x"]
        rely3 = rel_coords["Point_3"]["y"]

        # Pointer outline
        self.pointer_outline = self.canvas.create_polygon(center_x/relx1 + shift_x, center_y/rely1 + shift_y, 
                                           center_x*relx2 + shift_x, center_y*rely2 + shift_y, 
                                           center_x*relx3 + shift_x, center_y/rely3 + shift_y, 
                                           fill= "black", tags= ["wheel", "pointer", "pointer_outline"])
        
        outline_scale = self.settings["Pointer"]["Outline"]["Scale"]
        self.canvas.scale(self.pointer_outline, ((center_x * ((relx1 + relx2 + relx3) / 3) + shift_x) * self.settings["Pointer"]["Outline"]["Shift_x"]), 
                          (center_y + shift_y), outline_scale, outline_scale)

        # Main pointer
        self.pointer_index = self.canvas.create_polygon(center_x/relx1 + shift_x, center_y/rely1 + shift_y, 
                                   center_x*relx2 + shift_x, center_y*rely2 + shift_y, 
                                   center_x*relx3 + shift_x, center_y/rely3 + shift_y, 
                                   fill= RGBtoHex(*self.settings["Pointer"]["Colour"]), tags= ["wheel", "pointer"])

class Wheel:
    '''
    Wheel object
    '''
    def __init__(self, root: tk.CTk, canvas: tk.CTkCanvas, options: Options, settings: dict, shiftx: int= 0, shifty: int= 0):
        self.root = root
        self.canvas = canvas

        self.wheelCanvas = tk.CTkCanvas()

        self.options = options
        self.settings = settings

        self.screen_width = self.canvas.winfo_screenwidth()
        self.screen_height = self.canvas.winfo_screenheight()
        #self.wheelCanvas = tk.Canvas(self.canvas, width= screen_width / 2, height= screen_width / 2, bg = rgbToHex(*self.settings["Background_colour"]))
        #self.wheelCanvas.pack(in_ = self.canvas, expand= True)
        #self.wheelCanvas.place(in_ = self.canvas, anchor= "center", relx = 1, rely = 1)

        self.shiftx = shiftx
        self.shifty = shifty

        self.windowWidth = self.root._current_width
        self.windowHeight = self.root._current_height

        self.wheel_centerX = (self.screen_width // 2) + self.shiftx
        self.wheel_centerY =  (self.screen_height // 2) + self.shifty

        self.radius = settings["Wheel"]["Radius"]
        self.outlineScale = 1.02
        self.innerWheelScale = 0.33
        self.innerWheelOutlineScale = 1.05

        self.pointer = Pointer(root, self.canvas, self.options, self.settings, self.radius)
        self.pointer.shiftx = shiftx
        self.pointer.shifty = shifty

        self.text_options = []
        self.wheel_slices = []

        self.selection_index = 0

        self.angle = 0
        self.rotations = 0
        self.spinning = False
        #self.spin_duration = 2000  # Total duration of spin in ms
        self.spin_random = random.uniform(1, 2 * self.settings["Spin"]["Randomness_scale"])
        self.spin_duration = self.settings["Spin"]["Duration"] * self.spin_random
        self.spin_speed = 360/self.spin_duration * self.settings["Spin"]["Speed_scale"] * self.spin_random
        self.at_choice = False

    def update(self, root: tk.CTk= None, canvas: tk.CTkCanvas= None, options: Options= None, 
               settings: dict= None, shiftx:int= None, shifty:int= None, **kwargs):
        self.root = root or self.root
        self.canvas = canvas or self.canvas
        if options is not None:
            self.options.clear()
            self.options = options
        self.settings = settings or self.settings
        self.shiftx = shiftx or self.shiftx
        self.shifty = shifty or self.shifty

        self.canvas.delete("wheel")

        self.windowWidth = self.root._current_width
        self.windowHeight = self.root._current_height

        #self.setScaling()
        #print("update")
        self.radius = self.settings["Wheel"]["Radius"]
        self.outlineScale = 1.02
        self.innerWheelScale = 0.33
        self.innerWheelOutlineScale = 1.05

        self.pointer.update(root= self.root, canvas= self.canvas, settings= self.settings, options= self.options, wheel_radius= self.radius)

        if len(kwargs) > 0:
            for k in kwargs:
                try:
                    self.__getattribute__(k)
                except:
                    continue
                else:
                    self.__setattr__(k, kwargs[k])

    def setChoice(self):
        '''
        Find which option the wheel landed on.
        '''
        selection_index = 0
        self.root.update()
        closest_angle =  max(self.options.getMinAngles())
        closest_option = self.options.getFromMinAngle(closest_angle)
        closest_text = closest_option.name

        '''for id in self.text_options:
            text_option_coords = self.canvas.coords(id)


            option_range = self.options.getFromName(self.canvas.itemcget(id, "text")).angle_range
            print(option_range, f"angle range for {self.canvas.itemcget(id, 'text')}")

            print(text_option_coords, "text_option_coords")

            # Make sure that the text option is on the correct side of the wheel
            if text_option_coords[0] > wheel_center[0]:

                # Create a bounding box around the option
                option_dimensions = [(text_option_coords[0], 
                                        text_option_coords[1] + angle_range//2), 
                                    (text_option_coords[0], 
                                        text_option_coords[1] - angle_range//2), 
                                    wheel_center]
                
                text_option_dimensions = self.boundingBox(wheel_center, option_dimensions)

                self.options.get(0).angle_range

                # self.options.getFromName(self.canvas.itemcget(i, "text")).colour_hex 
                if self.canvas.itemcget(id, "text") == "1":
                    print("Draw BBox")
                    pprint.pprint(text_option_dimensions)
                    pprint.pprint(option_dimensions)
                    self.drawBoundingBox(text_option_dimensions)

                #self.canvas.create_aa_circle(self.getCenterOfPoints(text_option_dimensions["points"]))
                #if (pointer_coords[1] - angle_range/2) >= text_option_coords[1] <= (pointer_coords[1] + angle_range/2):
                if self.isPointInYRange(pointer_tip, (text_option_dimensions["min"][1], text_option_dimensions["max"][1])):
                    #if self.isPointInXRange((text_option_dimensions["min"][0], text_option_dimensions["max"][0]), pointer_tip):
                    print("Is in box")
                    pprint.pprint((pointer_tip, text_option_dimensions))
                    closest_x = text_option_coords[0]
                    closest = id
                    closest_text = self.canvas.itemcget(id, "text")
                    closest_option = self.options.getFromName(closest_text)

                    print()
                    print(round(text_option_coords[1], 4), (pointer_tip[1] + angle_range // 2), "finding closest")
                    print(closest_x, closest, f"'{closest_text}'", closest_option, "closest_x, closest, closest_text, closest_option")
                    break'''

        #selection_index = (self.options.getIndexFromAngle((angle)%360))
        selection_index = int(self.options.getIndexFromName(closest_text))
        self.spin_end_angle = self.options.get(selection_index).angle_range["min"]

        self.selection_index = selection_index

        #self.spin_end_angle = 90

    def draw_wheel(self):
        #print(self.scaling, "scaling")

        #self.setScaling(10)
        self.canvas.delete("wheel")
        self.update()
        radius = self.radius * self.settings["Wheel"]["Scale"]

        centerX = self.wheel_centerX + self.settings["Wheel"]["Shift_x"]
        centerY = self.wheel_centerY + self.settings["Wheel"]["Shift_y"]

        #print(centerX, centerY, "centerX, centerY")

        # Wheel Outline
        self.canvas.create_aa_circle(centerX, centerY, int(radius*self.outlineScale), fill= "black", tags= ["wheel", "wheel_outline"])

        # Draw wheel
        self.wheel_slices = []
        for i, option in enumerate(self.options.options):
            #  + (45 * (1 + len(self.options) * 2 / 100))
            start_angle = i * (360 / len(self.options)) + -self.angle

            x1 = centerX- radius
            y1 = centerY- radius

            x2 = centerX + radius
            y2 = centerY + radius

            extent = (360 / len(self.options))

            self.wheel_slices.append(self.canvas.create_arc(x1, y1, x2, y2, start=start_angle, 
                                                            extent=extent, fill=option.colour_hex, 
                                                            outline="black", 
                                                            tags=["wheel", "spinner", option, option.name, f"{option}_slice"]))

        # Draw option text on the wheel
        self.text_options = []
        for i, option in enumerate(self.options.options):
            
            # + (45 * (1 + len(self.options) * 2 / 100))
            start_angle = i * (360 / len(self.options)) + self.angle
            end_angle = (i + 1) * (360 / len(self.options)) + self.angle
            
            mid_angle = (start_angle + end_angle) / 2


            #print(start_angle, end_angle, mid_angle)
            posx = centerX
            posy = centerY

            option.angle_range = {"max": end_angle%360, "min": start_angle%360}
            #print(option.angle_range, option, "angle_range, option")
            text_radius = radius * self.settings["Wheel"]["Text"]["Radius_scale"]
            x = posx + text_radius/1.5 * (math.cos(math.radians(mid_angle)))
            y = posy + text_radius/1.5 * (math.sin(math.radians(mid_angle)))

            option.position = (x, y)

            #print(option, option.position, "option")
            #text_option = self.canvas.create_text(x, y, text=option.name, font=("Arial", self.settings["Text"]["Wheel_size"]), fill="black", tags=["wheel", option, "text", f"{option}_text"])
            text_option = self.canvas.create_text(x, y, text=option.name, 
                                                  font=("Arial", -self.settings["Wheel"]["Text"]["Size"]), 
                                                  fill= RGBtoHex(*self.settings["Wheel"]["Text"]["Colour"]), 
                                                  tags=["wheel", option, option.name, "text", f"{option}_text"])


            self.text_options.append(text_option)

        # Scale and shift wheel and text to the center of the screen
        #print(w_width, w_height, "w_width, w_height")
        #self.canvas.scale("spinner", self.root._current_width // 2, self.root._current_height // 2, 1/self.scaling, 1/self.scaling)

        # Inner wheel outline
        self.canvas.create_aa_circle(centerX, centerY, int((radius*self.innerWheelScale)*self.innerWheelOutlineScale), fill= "black", tags= ["wheel", "wheel_inner", "wheel_outline", "wheel_inner_outline"])
        # Inner wheel
        self.canvas.create_aa_circle(centerX, centerY, int(radius*self.innerWheelScale), fill= "white", tags= ["wheel", "wheel_inner"])
        
        #self.canvas.scale("wheel", screen_width // 2 + self.shiftx, screen_height // 2 + self.shifty, self.settings["Spinner_scale"], self.settings["Spinner_scale"])

        self.pointer.draw()  # Create the pointer
    
    def rotate(self, angle: int):
        self.angle += angle
        self.draw_wheel()

    def spin(self, func: typing.Callable, *args, event= None):
        if not self.spinning:
            self.at_choice = False
            self.spinning = True

            #self.spin_end_angle = 180
            self.spinWheel(self.spin_speed, 0, func, args)

    def spinWheel(self, angle: int, elapsed: float, afterSpin: typing.Callable= None, *args):

        section_size = 4

        if elapsed < self.spin_duration:
            elapsed += 1

            # Stage 1 accelerate
            if elapsed < int(self.spin_duration / section_size):
                a = self.spin_speed / (self.spin_duration // section_size)

                self.rotate(a * elapsed)
            
            # Stage 2 spin a bunch
            elif elapsed <= int((section_size-1)*(self.spin_duration / section_size)):
                self.rotate(self.spin_speed)

            # Stage 3 decelerate
            else:
                t_section = (elapsed - 3*(self.spin_duration // section_size))
                a = (self.spin_speed / t_section )

                self.rotate(max(a, 0))

            self.angle %= 360
            self.angle = int(self.angle)
            
            self.root.after(self.settings["Auto_updates"]["Wheel_spin"], lambda: self.spinWheel(angle, elapsed, afterSpin, *args))

        else:
            self.setChoice()
            self.rotations += 1
            self.spinning = False
            self.at_choice = True
            if len(*args) > 0:
                afterSpin(*args)
            else:
                afterSpin()
            return True

class OptionsEditor:
    def __init__(self, root: tk.CTk, canvas: tk.CTkCanvas, options: Options, settings: dict):
        self.root = root
        self.canvas = canvas
        self.options = options
        self.settings = settings

        self.screen_width = self.canvas.winfo_screenwidth()
        self.screen_height = self.canvas.winfo_screenheight()

        self.isLabelDrawn = False
        self.label: tk.CTkLabel = self.drawLabel()

        self.isBoxDrawn = False
        self.textBox: tk.CTkTextbox = self.drawBox()

        self.draw()
        

        self.inBox = []

    def deleteLabel(self):
        self.isLabelDrawn = False
        self.canvas.delete(self.label.winfo_id())

    def deleteBox(self):
        self.isBoxDrawn = False
        self.canvas.delete(self.textBox.winfo_id())

    def drawLabel(self):
        if self.isLabelDrawn:
            self.deleteLabel()

        self.isLabelDrawn = True
        return tk.CTkLabel(self.canvas, anchor= "s", font=("Arial", -self.settings["Option_editor"]["Label"]["Size"]), 
                             text_color= rgbToHex(*self.settings["Option_editor"]["Label"]["Colour"]), 
                             text= self.settings["Option_editor"]["Label"]["Text"])

    def drawBox(self):

        old_box = None
        if self.isBoxDrawn:
            old_box = self.textBox

        self.isBoxDrawn = True
        txtBox = tk.CTkTextbox(self.canvas, activate_scrollbars= True)
        txtBox.configure(fg_color= rgbToHex(*self.settings["Option_editor"]["Box"]["Foreground_colour"]),
                         border_width= self.settings["Option_editor"]["Box"]["Border_width"], 
                         border_color= rgbToHex(*self.settings["Option_editor"]["Box"]["Border_colour"]), 
                         font= ("TkFixedFont", self.settings["Option_editor"]["Text"]["Size"]))

        if old_box is not None:
            old_box.destroy()
        
        return txtBox

    def drawOptions(self):
        self.textBox.delete("1.0", "end-1c")
        for n in range(len(self.options.names), 0, -1):
            self.textBox.insert("0.0", f"{self.options.names[n-1]}\n")
        self.fromBox()

    def draw(self):
        '''
        Draw options editor
        '''
        self.label = self.drawLabel()
        self.textBox = self.drawBox()

        self.textBox.place_configure(in_= self.canvas, anchor= 'sw', relx= 0, rely= 1, relheight= 0.94, relwidth= 0.2)
        self.label.place_configure(in_= self.textBox, anchor= "s", relx= 0.45, rely= -0.005)

        self.drawOptions()

    def reconfig(self):
        self.textBox.configure(fg_color= rgbToHex(*self.settings["Option_editor"]["Box"]["Foreground_colour"]),
                                border_width= self.settings["Option_editor"]["Box"]["Border_width"], 
                                border_color= rgbToHex(*self.settings["Option_editor"]["Box"]["Border_colour"]), 
                                font= ("TkFixedFont", self.settings["Option_editor"]["Text"]["Size"]))
        
        self.label.configure(font=("Arial", -self.settings["Option_editor"]["Label"]["Size"]), 
                             text_color= rgbToHex(*self.settings["Option_editor"]["Label"]["Colour"]), 
                             text= self.settings["Option_editor"]["Label"]["Text"])

    def update(self, root: tk.CTk = None, canvas: tk.CTkCanvas= None, options: Options= None, settings: dict= None, 
               autoConfig:bool= True, redraw: bool= False):
        toRedraw = redraw

        focused = self.root.focus_get()

        if focused is not None:
            if str(self.textBox.winfo_name()) not in str(focused):
                if root != self.root and root is not None:
                    self.root = self.root
                    toRedraw = True

                if canvas != self.canvas and canvas is not None:
                    self.canvas = self.canvas
                    toRedraw = True

                self.options = options or self.options

                self.settings = settings or self.settings

                if redraw or (toRedraw and autoConfig):
                    self.draw()
                else:
                    self.reconfig()
                    self.drawOptions()

    def fromBox(self):
        '''
        Gets what is in the text box and assigns it to the `inBox` variable
        '''
        self.inBox = self.textBox.get('0.0', 'end-1c').replace(" ", "").splitlines(False)

class SpinningWheel():
    '''
    Spinning Wheel based off of "Anirudh-Kulkarni" on github 
    https://github.com/Anirudh-Kulkarni/Spinning-Wheel-Game/blob/main/spinning_wheel.py
    '''
    def __init__(self, root: tk.CTk, options: dict[str,dict] | list[str], settings: dict):
        self.widgets: list[tk.CTkBaseClass] = []

        self.settings = settings
        self.optionsPath = self.settings["Paths"]["Options"].replace("//", app_path)
        
        root.update()

        self.root = root

        self.canvas = tk.CTkCanvas(root, width= screen_width, height= screen_height, bg= rgbToHex(*self.settings["Background_colour"]))
        self.canvas.pack(in_= root, fill= "both", expand= True)
        
        self.widgets.append(self.canvas)

        self.screen_width = self.canvas.winfo_screenwidth()
        self.screen_height = self.canvas.winfo_screenheight()

        self.baseScale = (self.root._current_height / self.root._current_width) / 100

        #self.wheelCanvas = tk.Canvas(self.canvas, width= screen_width / 2, height= screen_width / 2, bg = rgbToHex(*self.settings["Background_colour"]))
        #self.wheelCanvas.pack(in_ = self.canvas, expand= True)
        #self.wheelCanvas.place(in_ = self.canvas, anchor= "center", relx = 1, rely = 1)

        self.wheel_posx = screen_width / 2
        self.wheel_posy =  screen_height / 2

        self.text_options: list[tk.CTkLabel] = []
        self.wheel_slices = []
        self.options: Options = setOptions(options)

        self.optionsBox = OptionsEditor(root, self.canvas, self.options, settings)

        self.widgets.append(self.optionsBox.textBox)
        self.widgets.append(self.optionsBox.label)


        self.wheel = Wheel(root, self.canvas, self.options, self.settings, shiftx= self.optionsBox.textBox._current_width)
        '''self.selection_index = random.randint(0, self.options.length -1)
        self.choice_obj = self.options.get(self.selection_index)
        #self.spin_end_angle = random.uniform(self.choice_obj.angle_range["min"], self.choice_obj.angle_range["max"])
        self.spin_end_angle = self.choice_obj.angle_range["max"]/2
        #self.spin_end_angle = 90'''

        self.water_mark = tk.CTkLabel(master= self.root, text= "By: Snakyboopface-Tori", font= ("Arial", 25), bg_color= rgbToHex(*self.settings["Background_colour"]))
        self.water_mark.place_configure(in_ = self.root, relx= 0.99, rely= 0.99, anchor= 'se')


        self.angle = 0
        self.rotations = self.angle / 360
        self.spinning = False
        self.spin_speed = 5  # Starting speed
        self.acceleration = 2.0  # deceleration factor
        #self.spin_duration = 2000  # Total duration of spin in ms
        self.spin_duration = 20
        self.at_choice = False

        self.wheel.draw_wheel()

        self.isAddWindowOpen = False
        self.addTextBox = None
        self.isRemoveWindowOpen = False
        self.removeTextBox = None
        self.addOptionWindow = None
        self.removeOptionWindow = None

        self.fullscreen_state = False

        '''Bind Hotkeys'''
        # Reload program hotkey
        self.reload_hotkey = f'<{settings["Hotkeys"]["Reload"]}>'
        root.bind(self.reload_hotkey, self.reloadFromHotKey)

        # Hot key to spin wheel
        self.spin_hotkey = f'<{settings["Hotkeys"]["Spin"]}>'
        root.bind(self.spin_hotkey, self.spinFromHotKey)

        '''Buttons'''
        # Button to spin wheel
        self.spin_button = tk.CTkButton(self.canvas, text="Spin the Wheel", font= ("Arial", self.settings["Buttons"]["Text_size"]), 
                                        corner_radius= 10, command=self.spinFromButton, 
                                        fg_color= rgbToHex(*self.settings["Buttons"]["Colour"]),
                                        hover_color= RGBtoHex(*adjustRGBValue(*self.settings["Buttons"]["Colour"], 0.75)))
        self.spin_button.place(in_ = self.canvas, anchor= 'center', 
                               relx= 0.5 + relativeOffset(self.optionsBox.textBox._current_width, self.screen_width), rely= 0.85, 
                               relheight= 0.05 * self.settings["Buttons"]["Scale"], 
                               relwidth= 0.11 * self.settings["Buttons"]["Scale"])

        self.widgets.append(self.spin_button)

        # Import options button
        self.importIconDark = PIL.Image.open(self.settings["Paths"]["Icons"]["Import"].replace("//", app_path))
        self.importIconLight = self.invertIcon(self.importIconDark)
        self.importImage = tk.CTkImage(self.importIconLight)
        for c in list(self.settings["Buttons"]["Colour"]):
            if c > (256//1.25):
                self.importImage = tk.CTkImage(self.importIconDark)
        
        self.importButton = tk.CTkButton(self.canvas, text= "", image= self.importImage, font= ("Arial", self.settings["Buttons"]["Text_size"]), 
                                        corner_radius= 10, fg_color= rgbToHex(*self.settings["Buttons"]["Colour"]),
                                        hover_color= RGBtoHex(*adjustRGBValue(*self.settings["Buttons"]["Colour"], 0.75)),
                                        command= self.importOptions)
        self.importButton.place_configure(in_= self.canvas, anchor= "ne", relx= 0.99, rely= 0.01, 
                                          relheight= 0.05 * self.settings["Buttons"]["Scale"], 
                                          relwidth= 0.05 * self.settings["Buttons"]["Scale"])

        self.importOptionsWindow: Import_Options.ImportOptions= None

        self.widgets.append(self.importButton)

        self.isUpdating = False

        self.autoUpdate()

    def invertIcon(self, image: PIL.Image):
        if image.mode == 'RGBA':
            r,g,b,a = image.split()
            rgb_image = PIL.Image.merge('RGB', (r,g,b))

            inverted_image = PIL.ImageOps.invert(rgb_image)

            r2,g2,b2 = inverted_image.split()

            final_transparent_image = PIL.Image.merge('RGBA', (r2,g2,b2,a))
            return final_transparent_image


        else:
            inverted_image = PIL.ImageOps.invert(image)
            return inverted_image

    def createImportOptionsWindow(self):
        self.importOptionsWindow = Import_Options.ImportOptions(self.settings, 
                                                           width= self.screen_width // 8,
                                                           height= self.screen_height // 10, 
                                                           x= int(self.screen_width // 2), 
                                                           y= int(self.screen_height // 2),
                                                           onImport= {
                                                               "callable": self.updateOptions, 
                                                               "kwargs": {
                                                                   "update_all": True,
                                                                   }})
        self.importOptionsWindow.draw()
        self.root.update()
        if self.importOptionsWindow.root.winfo_name() != self.root.focus_get().winfo_name():
            self.importOptionsWindow.root.focus_force()


    def importOptions(self, *args):
        if self.importOptionsWindow is not None:
            print(self.importOptionsWindow.isRootDrawn)
            if self.importOptionsWindow.isRootDrawn:
                self.importOptionsWindow.root.focus_force()
            else:
                self.createImportOptionsWindow()
        else:
            self.createImportOptionsWindow()

    def spinFromButton(self, *args):
        self.wheel.spin(self.finalize_spin)

    def spinFromHotKey(self, *args):
        curFocus = str(self.root.focus_get())
        if curFocus == ".!ctkcanvas" or curFocus == ".":
            self.wheel.spin(self.finalize_spin)

    def reloadFromHotKey(self, *args):
        curFocus = str(self.root.focus_get())
        if curFocus == ".!ctkcanvas" or curFocus == "." and self.isUpdating is False:
            self.update(force_redraw= True)
            self.root.focus_set()

    def onDestroyAdd(self, event):
        self.isAddWindowOpen = False

    def onDestroyRemove(self, event):
        self.isRemoveWindowOpen = False

    def updateOptions(self, changed_options, update_all= False):
        updated_options = setOptions(changed_options, self.options)
        old_options = self.options
        if updated_options != old_options:
            self.options.clear()
            self.options = updated_options
            if self.options.toDict() not in [{}, [], None, "", ]:
                saveJson(self.optionsPath, self.options.toDict())
        if update_all:
            self.update(update_options= False)
        
    def updateSettings(self, event= None):

        # Checks if in focus or if should update when not in focus
        current_focus = self.root.focus_get()
        if current_focus not in [".", None] or self.settings["Auto_updates"]["When_not_focused"] is True:
            # load settings
            old_settings = self.settings

            # Prevents crashes when trying to update when settings are being updated
            try:
                new_settings = loadJson(settings_path)
            except:
                new_settings = old_settings

            # Check if settings are equal
            if old_settings != (new_settings):
                self.settings = new_settings

                # set background
                if old_settings["Background_colour"] != self.settings["Background_colour"]:
                    self.canvas.config(background= rgbToHex(*self.settings["Background_colour"]))

                # update buttons
                if old_settings["Buttons"] != self.settings["Buttons"]:
                    self.spin_button._fg_color = rgbToHex(*self.settings["Buttons"]["Colour"])
                    self.spin_button._hover_color = RGBtoHex(*adjustRGBValue(*self.settings["Buttons"]["Colour"], 0.75))
                    self.spin_button.configure(height=self.settings["Buttons"]["Height"], width=self.settings["Buttons"]["Width"], 
                                               font= ("Arial", self.settings["Buttons"]["Text_size"]))

                    self.importIconDark = PIL.Image.open(self.settings["Paths"]["Icons"]["Import"].replace("//", app_path))
                    self.importIconLight = self.invertIcon(self.importIconDark)
                    self.importImage = tk.CTkImage(self.importIconLight)
                    for c in list(self.settings["Buttons"]["Colour"]):
                        if c > (256//1.25):
                            self.importImage = tk.CTkImage(self.importIconDark)

                    self.importButton._fg_color = rgbToHex(*self.settings["Buttons"]["Colour"])
                    self.importButton._hover_color = RGBtoHex(*adjustRGBValue(*self.settings["Buttons"]["Colour"], 0.75))
                    self.importButton.configure()
                    self.importButton.place_configure(in_= self.canvas, anchor= "ne", 
                                                      relx= 0.99, rely= 0.01, 
                                                      relheight= 0.05 * self.settings["Buttons"]["Scale"], 
                                                      relwidth= 0.05 * self.settings["Buttons"]["Scale"])

                # Update options list
                self.optionsBox.update(settings= self.settings)

                # update keybinds
                if old_settings["Hotkeys"] != self.settings["Hotkeys"]:
                    root.unbind(self.reload_hotkey)
                    self.reload_hotkey = f'<{settings["Hotkeys"]["Reload"]}>'
                    root.bind(self.reload_hotkey, self.updateSettings)

                    root.unbind(self.spin_hotkey)
                    self.spin_hotkey = f'<{self.settings["Hotkeys"]["Spin"]}>'
                    root.bind(self.spin_hotkey, self.start_spin)

    def update(self, *args, force_redraw:bool= False, auto_config= True, update_options: bool= True):
        if not self.spinning and self.isUpdating is False:
            self.isUpdating = False
            self.updateSettings()

            if update_options:
                self.optionsBox.fromBox()
                changed_options = self.optionsBox.inBox
                self.updateOptions(changed_options)

            self.screen_width = root.winfo_screenwidth()
            self.screen_height = root.winfo_screenheight()

            auto_config = not force_redraw
            self.optionsBox.update(options= self.options, autoConfig= auto_config, redraw= force_redraw)

            # Update watermark
            self.water_mark.configure(bg_color= RGBtoHex(*self.settings["Background_colour"]))

            # Update icon
            self.root.iconbitmap(self.settings["Paths"]["Icons"]["Window"].replace("//", app_path))

            # Draw wheel last
            self.wheel.update(root= self.root, canvas= self.canvas, options= self.options, settings= self.settings)
            self.wheel.draw_wheel()

            self.root.update()

            self.isUpdating = False

    def autoUpdate(self):
        self.update(force_redraw= False)
        self.root.after(self.settings["Auto_updates"]["Main"], self.autoUpdate)
    
    def saveResult(self, path: str, result: str):
        with open(path, "a") as f:
            f.truncate(0)
            f.write(result)
    
    def start_spin(self, event= None):
        if not self.spinning:
            self.at_choice = False
            self.spinning = True
            #self.angle *= 1 + random.uniform(1, 45) # Start angle for the spin
            self.angle = 0
            self.wheel.draw_wheel()
            self.wheel.spin(self.finalize_spin)

    def remove_from_wheel(self):
        chosen = self.options.get(self.wheel.selection_index)
        self.options.remove(chosen)
        self.optionsBox.update(options= self.options)
    
    def ask_question(self, func, q_input):
        # Show the popup dialog with a question
        response = boolBox(self.settings, height= self.screen_height//10, width= self.screen_width//7,
                            x= self.screen_width // 2, y= self.screen_height//2, text= q_input)
        response.onYes = [func]
        response.draw()
        self.canvas.update()
        response.root.focus_force()

    def finalize_spin(self):
        selection_i = self.wheel.selection_index
        selection = self.options.get(self.wheel.selection_index)

        self.saveResult(self.settings["Paths"]["Output"].replace("//", app_path), selection.name)

        if self.settings["Prompt_remove_option"] is True and self.settings["Auto_remove_option"] is False:
            self.ask_question(self.remove_from_wheel, f'Would you like to remove: "{self.options.get(selection_i).name}"')
        elif self.settings["Auto_remove_option"]:
            self.remove_from_wheel()

 
if __name__ == "__main__":

    root = tk.CTk()

    monitors = screeninfo.get_monitors()
    for m in monitors:
        if m.is_primary:
            width = m.width//2
            height = m.height//2

    # Center the window on the screen
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    
    canvas_x = (screen_width // 10)
    canvas_y = (screen_height // 10)
    
    # Set the size and location of the window (width x height + x + y)
    root.geometry(f"{width}x{height}+{canvas_x}+{canvas_y}")

    #time.sleep(25)
    #root.geometry(f"{screen_width}x{screen_height}+{0}+{0}")

    root.title("Spin Wheel")

    settings = loadJson(settings_path)

    options = loadJson(settings["Paths"]["Options"].replace("//", app_path))

    icon_path = settings["Paths"]["Icons"]["Window"].replace("//", app_path)
    root.iconbitmap(icon_path)
    
    wheel = SpinningWheel(root, options, settings)
    root.mainloop()
