# UWB Live Map

Tracks a person indoors in real time with ultra-wideband (UWB) radio boards, draws them on a live map, and warns when they step into a danger zone.

![Live map showing the tag inside the danger zone](screenshot.png)

*Black squares are the fixed anchors, the shaded area is the danger zone, and the blue line is the last 50 positions. Screenshot cropped by Claude.*

![Replay of a saved walk](replay.gif)

## Why

Construction workers get hurt when they walk into areas they shouldn't be in. GPS doesn't work well indoors, so this project uses UWB radio to see how well a low-cost system can track someone and warn them.

## What it does

- Reads live positions from a UWB tag over USB
- Shows the tag moving on a map of the room
- Turns the dot red and shows DANGER when the tag enters the danger zone
- Draws a trail of recent movement
- Saves every walk to its own timestamped file

## How it works

1. Four boards (anchors) sit at known spots around the room.
2. The tag times radio signals to each anchor and turns the times into distances.
3. The tag's firmware combines the distances into an x, y position and sends it over USB.
4. `live_map.py` reads each line, pulls out the position, checks it against the danger zone, and updates the map.

## Hardware

- 5 Decawave DWM1001-DEV boards (4 anchors, 1 tag)
- Power for each anchor (battery or USB)
- Micro-USB cable from the tag to a computer

## Setup

Install the libraries:

```
pip install matplotlib pyserial
```

Set up the boards over a serial terminal at 115200 baud (press Enter twice to get the `dwm>` prompt):

- Put every board on the same network with `nis`
- Make one anchor the initiator with `nmi`
- Give each anchor its position in millimetres with `aps x y z`

## Running it

1. Power the anchors and plug in the tag.
2. In a serial terminal, type `les` on the tag to start the readings, then close the terminal without unplugging the tag.
3. In `live_map.py`, change `COM3` to your tag's port.
4. If your anchors are in different spots, update the `plt.plot` anchor coordinates.
5. Run `live_map.py`.

## Early results

These are first tests in a cluttered bedroom, with one recording per distance.

**Distance between two boards on the floor**

| Real distance | Average reading | Error | Spread (std. dev.) |
|---|---|---|---|
| 1 m | 1.013 m | +1.3 cm | 4.6 cm |
| 2 m | 2.268 m | +26.8 cm | 12.7 cm |
| 3 m | 3.324 m | +32.4 cm | 20.9 cm |

**Position inside a 1 x 2 m area with 4 anchors**

| Spot | Error |
|---|---|
| Middle | 4 to 5 cm |
| Beside an anchor | 9 to 19 cm |

The larger distance errors are probably from signals reflecting off the floor and furniture, but that hasn't been tested yet.

## Known limits

- Tracks one tag at a time
- Position often drops out when the tag is right beside an anchor
- Accuracy gets worse outside the area between the anchors
- The reported position seems to trail real movement by a fraction of a second, so warnings can come late

## Next steps

- [ ] Measure how late the danger zone warning is
- [ ] Calculate position from the raw distances to cut the delay
- [ ] Map the room's distance errors and correct for them
- [ ] Predict when someone is about to enter the zone
- [ ] Run the tag without a USB cable
