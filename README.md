# Wheel-Of-Names-App
A relatively simple wheel of names app using Python and <a href="https://github.com/tomschimansky/customtkinter">CustomTkinter</a>.

## Settings
**<ins>_Settings Path_</ins>** If using the `exe` (contained in the *7zip*), the settings will be in in *"`app_path`\\_internal\\Data\\Wheel_settings.json"*

- **`Background`** The background colour of the main window.
- **`Prompt_remove_option`** Whether or not to prompt for the removal of the chosen option **<ins>_IMPORTANT:_</ins> Will not prompt if `Auto_remove_option` is `true`**.
- **`Auto_remove_option`** Whether of not to auto remove the chosen option.
- **`Spin`** Settings for controlling the spin of the wheel.
    - **`Duration`** The duration of the spin.
    - **`Randomness_scale`** Scales the randomness applied to the duration and speed of the spin _`(1 = a randomness multiplier of 2, 2 = a randomness multiplier of 4, etc)`_.
    - **`Speed_scale`** Scales the speed of the spin.
 
- **`Buttons`** Settings for controlling the buttons.
    - **`Text_size`** The size of the text on buttons.
    - **`Scale`** The scale of the buttons.
    - **`Height`** The height of buttons **<ins>_IMPORTANT:_</ins> Does not apply to all buttons**.
    - **`Width`** The width of buttons **<ins>_IMPORTANT:_</ins> Does not apply to all buttons**.
    - **`Colour`** Fill colour of the the buttons.
 
- **`Option_editor`** Settings for controlling the options editor.
    - **`Box`** Settings for controlling the textbox of the options editor.
      - **`Border_width`** The width of the outline of the textbox.
      - **`Border_colour`** The colour of the textbox outline.
      - **`Foreground_colour`** The fill colour of the textbox.
     
    - **`Label`** Settings for controlling the label of the options editor.
        - **`Text`** The text string of the label.
        - **`Size`** The size of the label.
        - **`Colour`** The colour of the label text.
     
    - **`Text`** Settings for controlling the input text of the textbox.
        - **`Size`** The size of the text in the textbox.
        - **`Colour`** The colour of the text in the textbox.
     
- **`Wheel`** Settings for controlling the wheel.
    - **`Radius`** The radius of the wheel.
    - **`Scale`** The scale of the wheel.
    - **`Shift_x`** Allows for shifting the wheel along the X axis.
    - **`Shift_y`** Allows for shifting the wheel along the Y axis.
    - **`Text`** Settings for controlling the text on the wheel.
        - **`Size`** The size of the text on the wheel.
        - **`Colour`** The colour of the text on the wheel.
        - **`Radius_scale`** Allows for adjusting the radius of the text on the wheel.
     
- **`Pointer`** Settings for controlling the pointer.
    - **`Colour`** The colour of the pointer.
    - **`Relative_coordinates`** Settings for controlling the coordinates of the pointer relative to the window.
        - **`Point_1`** The coordinates of the first point.
        - **`Point_2`** The coordinates of the second point.
        - **`Point_3`** The coordinates of the third point.
     
    - **`Outline`** Settings for controlling the outline of the pointer.
        - **`Scale`** The scale of the pointer outline.
        - **`Shift_x`** Allows for shifting the pointer outline along the X axis **<ins>_IMPORTANT:_</ins> Is NOT absolute values. Values are relative to the window**
     
    - **`Hotkeys`** Settings for controlling the hotkeys.
        - **`Spin`** The hotkey for spinning the wheel.
        - **`Reload`** The hotkey for reloading the app  **<ins>_IMPORTANT:_</ins> Unlike the auto-update, using this hotkey will force certain widgets to re-draw which may cause flickering**
     
- **`Auto_updates`** Settings for controlling auto-updates.
    - **`When_not_focused`** Whether or not to update when the app is in focus or not.
    - **`Main`** The time in ms between each auto-update.
    - **`Wheel_spin`** The time in ms between each spin of the wheel.
 
- **`Paths`** Settings for controlling the paths for the app.
    - **`Options`** The path for where to read and store the options.
    - **`Output`** The path for where to write the selected option.
    - **`Icons`** Settings for controlling the paths for icons.
        - **`Window`** The path to the window icon.
        - **`Open_explorer`** The path to the "Open file explorer" icon.
        - **`Import`** The path to the "Import" icon.
## Known Issues
- ~~Import button in main window not auto-updating correctly.~~ (Should be solved now)<p> 
      ~~- **Temp fix** Hover over the button the forces it to update.~~ 
- Popup windows "snapping" back to previous positions/scales when attempting to move/scale them. <p>
      - **Temp fix** No known solution atm, if you find out please lmk or update this yourself.
- BoolBox requiring restart to realize setting updates. <p> 
      - **Temp fix** Restart after adjusting BoolBox/Popup settings.

# Attributions
<a href="https://commons.wikimedia.org/wiki/File:Windows_10_File_Explorer_icon.png">Microsoft</a>, Public domain, via Wikimedia Commons <p>
<a href="https://www.flaticon.com/free-icons/import" title="import icons">Import icons created by Dixit Lakhani_02 - Flaticon</a>

# AI Disclosure
I (Snakyboopface-Tori) used NO generative ai during the process of planning, developing, debugging, optimizing, publishing, or any other stage of the creation of this program.
