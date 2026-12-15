import os
import json

'''Current working app directory'''
app_path: str = os.path.dirname(os.path.realpath(__file__))

'''Path to settings'''
settings_path = f"{app_path}\\Data\\Wheel_Settings.json"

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
        #print(list(data.keys()), "data")
        json.dump(data, f)

def adjustRGBValue(r: int, g: int, b: int, shift: float | int):
    '''
    Adjust the HSV "V" of an RGB colour
    '''
    r = int((r*shift)%256)
    g = int((g*shift)%256)
    b = int((b*shift)%256)
    return (r, g, b)