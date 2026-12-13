```
                    > ========================================================= <
                        ██████╗ ██╗  ██╗██╗██████╗ ██████╗ ██╗██╗   ██╗███████╗
                       ██╔═══██╗╚██╗██╔╝██║██╔══██╗██╔══██╗██║██║   ██║██╔════╝
                       ██║   ██║ ╚███╔╝ ██║██║  ██║██████╔╝██║██║   ██║█████╗
                       ██║   ██║ ██╔██╗ ██║██║  ██║██╔══██╗██║╚██╗ ██╔╝██╔══╝
                       ╚██████╔╝██╔╝ ██╗██║██████╔╝██║  ██║██║ ╚████╔╝ ███████╗
                        ╚═════╝ ╚═╝  ╚═╝╚═╝╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═══╝  ╚══════╝
                    > ========================================================= <
```

# Features
- List removable devices with size and model
- Info — full device details (path, size, model, filesystem, label, mount point)
- Burn — write an ISO to a device with dd
- Format — vfat, ext4, ntfs, exfat with optional label
- Wipe — remove all filesystem signatures
- Safety checks — refuses root disk, auto-unmounts, checks ISO fits
- Auto-sudo — elevates only destructive operations
- Typo hints — "did you mean: list?"

# Installation
```
pipx install oxidrive
```
> Don't have `pipx`? Install it first, then re-run the command above:
> `pacman -S python-pipx`

# Usage
```
list                                          # list removable devices
info <device-name/number>                     # show device details
format <device-name/number>                   # format a device
wipe <device-name/number>                     # wipe signatures
burn <path-to-iso> <device-name/number>       # write an ISO to a device
clear                                         # clear terminal
help                                          # show help menu
version                                       # show version
q                                             # quit

# TIP: you can use the number next to a device instead of its full path.

```

<p align="center"><sub>Made by Arkovyx</sub></p>
