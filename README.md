<h1 align='center'> Gooey Spackle </h1>
<h2 align='center'> A customizable GUI front end for wpctl </h2>

<p align='center'>
    <img src='showcaseimage0.png' alt='Showcase image of gooey spackle in glorious action'>
</p>

## About

Gooey Spackle is a graphical front end for the wireplumber ctl commands such as `wpctl status` and `wpctl set-default` making it easy to switch between your sinks and sources with the click of a button and perhaps in the future, the tap of a key.


<p align='center'>
<img src='showcaseimage1.png' alt='Showcase image of gooey spackle in glorious action with an anime girl to the side'>
</p>

## Requirements
#### Running the AppImage:
- pipewire 
- wireplumber
- sh or bash

#### If compiling yourself or just running with raw python:
- pipewire 
- wireplumber
- sh or bash
- python
- pygame-ce `regular pygame would probably be fine as well`

<br>


## Installation
#### Linux executable:

Simply download the release named `gooeyspackle.tar.gz`

Then once the [requirements above](#Requirements) are met unpack the `tar.gz` and run `./gooeyspackle`.

Then you can [configure](#Configuration) to your heart's content.

<br>


#### Running raw with python:
Download the source code with,
```bash
git clone https://github.com/Aslo222/gooey-spackle.git
```

Make sure you have the [requirements above](#Requirements) installed,
```bash
# use your favorite package manager
pipewire wireplumber python

python -m pip install pygame-ce
```

Run the `gooeyspackle.py` file with python,
```bash 
python gooeyspackle.py
```

Then you can [configure](#Configuration) to your heart's content.

If you want to build it yourself you can use something like [pyinstaller](https://github.com/pyinstaller/pyinstaller).

<br>

## Configuration

A configuration file mirroring this one will have everything you need and is automatically created upon first startup in ~/.config/gooeyspackle

```conf
[MAIN]
starting-window-size    = (1000,1000)
update-frequency        = 5 #seconds
scroll-modifier         = 50

[COLOR]
button-color        = (40, 23, 57)
accent-color        = (40, 23, 57)
background-color    = (10, 10, 15)
font-color          = (79, 117, 189)

[FONT]
font                = 'defaultFont.ttf' # set this to 'system-font' if you want to use your systems font
font-size           = 14
```

- Within this you can change the default window size, the update interval, the scroll speed, the colors, the font type, and the font size.

- The window size is measured in pixels; if you have a 4K monitor, I recommend going with a size of `(2000,2000)` and a font size of `20`.

- The update frequency changes how often the update logic is run and is measured in seconds.

- The scroll modifier changes how fast it scrolls. It will not scroll if everything is on the screen, or at least it shouldn't.

- The colors are RGB values.

- If you do change the font, I recommend using a monospace font so that the active sink/source indicator remains spaced properly; you can also just set the value to `'system-font'`.

- The entire config file must remain intact; there is no logic for missing items in the config file, and everything is interpreted with `ast.literal_eval()` so all the values must be present and the correct type `i.e: string, tuple, integer` otherwise the code will break. 

<br>

## Caviates

- This was built and tested on Void Linux only (so far anyway). Depending on what distro you use, your mileage may vary.

- I made this for myself and don't really plan to maintain it actively, but I figured I would post it so others could use it if they so wish.

- If something doesn't work on your system, you are welcome to fix it and add a fork or request to add it to this repository.

<br>

## Future Plans

- In the future I will probably add keyboard functionality, as my workflow seems to be moving that way.

- The default fonts and colors are subject to change, but that is all customizable anyway.

- Any bugs that pop up may or may not be fixed. This depends on whether or not they occur in my environment or if I see an issue and have some extra time to try and fix it.

