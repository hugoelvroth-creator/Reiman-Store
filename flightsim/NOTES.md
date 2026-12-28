# Flight Game

A Boeing 757 flight simulator for Linux on 64-bit Intel and AMD computers (x86_64).

## Start

Run `./run.sh`. It works from any folder. If the files lost their permissions, run `chmod +x run.sh flightsim.x86_64` first.

Keep `flightsim.x86_64` (the program) and `flightsim.pck` (the map, plane and scripts) in the same folder with these exact names.

## Language and engine

GDScript, made with Godot 4.8 stable. The Forward+ renderer uses Vulkan.

## What must be installed

- A graphics driver with Vulkan. On Ubuntu and Debian with Intel or AMD graphics: `sudo apt install mesa-vulkan-drivers libvulkan1`
- A desktop that runs X11 programs. On Wayland, that means XWayland.
- PulseAudio, PipeWire or ALSA for sound.

Godot does not need to be installed.

## Window

- App id on Wayland: `Flight game`
- Class on X11 (`WM_CLASS`): `Flight game`, instance `Godot_Engine`

The name has a space and a small g.

## Settings

Saved in `~/.local/share/godot/app_userdata/Flight game/settings.cfg`.

## Licence of the engine

Godot is free software under the MIT licence. The text is in `GODOT_LICENSE.txt`.
