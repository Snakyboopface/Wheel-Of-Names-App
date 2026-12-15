'''
:author: Snakyboopface-Tori
:date: 2026-11-25
:modified: 2026-12-13
'''
import random
import typing

from GlobalVariables import *
from GlobalFunctions import *

class Option:
    '''
    Option class for RollWheel app

    Contains the `name`, `colour`, `angle`, and `index` of an option.
    '''
    name = ""
    colour_hex = ""
    angle_range = {
        "max": 0,
        "min": 0
        }
    position = (0, 0)

    def __init__(self, name: str, angle_range: dict[str|int] = None, colour: str | list[int]= None):
        '''
        Option class for RollWheel app

        :param: `name` of the option
        :param: `angle_loc` angle location of the option
        :param: `index` of the option in the list of options
        :param: `colour` of the background of the option
        '''

        self.name = name
        self.angle_range = angle_range or self.angle_range

        if colour != None:
            if type(colour) == str:
                self.colour_hex = colour
            elif type(colour) == list or type(colour) == tuple:
                if len(colour) == 3:
                    self.colour_hex = rgbToHex(*colour)
                else:
                    raise Exception(IndexError(f"colour {colour} is not a valid colour. Colour must be  a str hex value or list/tuple RGB values, or None"))
            else:
                raise Exception(TypeError(f"colour {colour} is not a valid colour. Colour must be str, list/tuple, or None"))
        else:
            self.colour_hex = rgbToHex(*randomRGB())

    def fromDict(self, option: dict):
        self.name = list(option.keys())[0]
        self.angle_range = option[self.name].get("angle_range", self.angle_range)
        colour = option[self.name]["colour"] or randomRGB()
        self.colour_hex = rgbToHex(*colour)
        return self

    def toDict(self):
        return {
            "name": self.name,
            "angle_range": self.angle_range,
            "colour": hexToRGB(self.colour_hex)
        }

    def __repr__(self):
        return self.name

class Options:
    '''
    List class of `Option`
    '''

    options = []
    length = len(options)
    names = []

    coloursRGB = []
    coloursHex = []

    def __init__(self, options: list | tuple [Option]= []):
        self.options = options
        self.length = len(self.options)
        self.names = self.getNames()

        self.coloursRGB = self.getColoursRGB()
        self.coloursHex = self.getColoursHex()

    def update(self):
        self.length = len(self.options)
        self.names = self.getNames()
        self.coloursRGB = self.getColoursRGB()
        self.coloursHex = self.getColoursHex()

    def removeName(self, name: str):
        '''
        Remove the first occurance of option with name from list 
        '''
        for o in self.options:
            if o.name.strip() == name.strip():
                self.options.remove(o)
        '''if any((o:=n).name == name for n in self.options):
            self.options.remove(o)'''
        self.update()
        

    def remove(self, option: Option):
        '''
        Remove the first occurance of option from list 
        '''
        self.options.remove(option)
        self.update()

    def contains(self, option: Option):
        return option in self.options

    def containsName(self, name: str):
        return name in self.names

    def append(self, *options: Option):
        for o in options:
            self.options.append(o)
        self.update()

    def get(self, end: int, start: int= None) -> typing.Union[typing.Self, Option]:
        if start is not None:
            o = self.options[end:start]
        else:
            o = self.options[end]
        return o

    def getMinAngles(self) -> list[float|int]:
        angles = []
        for o in self.options:
            angles.append(o.angle_range["min"])
        return angles

    def getMaxAngles(self) -> list[float|int]:
        angles = []
        for o in self.options:
            angles.append(o.angle_range["max"])
        return angles

    def getFromName(self, name: str) -> Option:
        for o in self.options:
            if o.name == name:
                return o

    def getIndexFromName(self, name: str) -> int:
        for o in range(self.length):
            if self.options[o].name == name:
                return o

    def getFromAngle(self, angle: float | int) -> Option:
        for o in self.options:
            max_angle = o.angle_range["max"]
            min_angle = o.angle_range["min"]
            if max_angle >= int(angle) >= min_angle:
                return o

    def getFromMinAngle(self, angle: float | int) -> Option:
        for o in self.options:
            if int(o.angle_range["min"]) == int(angle):
                return o

    def getIndexFromAngle(self, angle: int) -> int:
            for o in range(len(self.options)):
                max_angle = self.options[o].angle_range["max"]
                min_angle = self.options[o].angle_range["min"]

                if max_angle >= int(angle) >= min_angle:
                    print(max_angle, int(angle), min_angle, o, "max_angle, angle, min_angle, index")
                    return o

    def getNames(self):
        names_list = []
        for o in self.options:
            names_list.append(o.name)

        return names_list

    def getColoursRGB(self):
        colours_list = []
        for o in self.options:
            colours_list.append(hexToRGB(o.colour_hex))

    def getColoursHex(self):
        colours_list = []
        for o in self.options:
            colours_list.append(o.colour_hex)

    def indexFromAngle(self, angle: int):
        for o in range(self.length):
            if self.options[o].angle_range["max"] >= angle >= self.options[o].angle_range["min"]:
                return o

    def setAngleRanges(self):
        for o in range(self.length):
            start_angle = o * (360 / len(self.options))
            end_angle = (o + 1) * (360 / len(self.options))
            self.options[o].angle_range = {"max": end_angle, "min": start_angle}

    def fromOptionList(self, options:list[Option]):
        op = Options()
        for o in range(options):
            op.append(o)
        return op

    def fromDict(self, options: dict[str, dict]):
        ops = Options()
        for o in list(options.keys()):
            op = Option(o, options[o]["angle_range"], colour= options[o]["colour"])
            if op not in ops.options:
                ops.append(op)
        return ops

    def toDict(self) -> dict:
        d = {}
        for o in self.options:
            d.update({o.name: 
                    {"angle_range" : {
                        "max": o.angle_range["max"],
                        "min": o.angle_range["min"]
                    },
                    "colour": hexToRGB(o.colour_hex)
                }
             })
        return d

    
    def clear(self):
        self.options = []
        self.update()

    def __len__(self):

        return len(self.options)

    def __str__(self):
        l = []
        for o in self.options:
            l.append(o.name)
        s = str(l)
        return s

def optionsOf(*args: str) -> Options:
    options = Options()
    for o in range(len(args)):
        min = o * (360 / len(args))
        max = (o + 1) * (360 / len(args))
        options.append(Option(args[o], angle_range= {"max": max, "min": min}))
    return options

if __name__ == "__main__":
    Option("pn", 1, 0)