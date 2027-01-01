import json
import random
import customtkinter as tk

from GlobalVariables import *


def loadJson(path: str):
    '''
    Load json
    '''
    with open(path, "r") as f:
        return json.load(f)

def saveJson(path: str, data):
    '''
    Save data to json
    '''
    with open(path, 'w') as f:
        json.dump(data, f, indent= 4)

def writeToFile(path: str, data):
    with open(path, 'w') as f:
        f.write(data)
    f.close()

def readFromFile(path: str):
    with open(path, 'r') as f:
        d = f.readline()
    f.close()
    return d

def randomRGB(min_r: int= 70, min_g: int= 70, min_b:int= 70, max_r:int= 255, max_b= 255, max_g= 255):
    '''
    Generate random RGB valye
    '''
    r = random.randint(min_r, max_r)
    g = random.randint(min_g, max_b)
    b = random.randint(min_b, max_g)
    return rgbToHex(r, g, b)

def rgbToHex(r= 255, g= 255, b= 255):
    '''
    Convert RGB values to HEX
    '''
    return "#%02x%02x%02x" % (r, g, b)

def hexToRGB(hex):
    hex = hex
    hex = hex.lstrip("#")
    return tuple(int(hex[i:i+2], 16) for i in (0, 2, 4))

def adjustRGBValue(r: int, g: int, b: int, shift: float | int):
    '''
    Adjust the HSV "V" of an RGB colour
    '''
    r = int((r*shift)%256)
    g = int((g*shift)%256)
    b = int((b*shift)%256)
    return (r, g, b)

def closeApp(*roots: tk.CTk):
    for r in roots:
        try:
            r.destroy()
        except:
            continue
    quit()