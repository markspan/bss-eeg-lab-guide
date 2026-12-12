---
layout: default
title: MATLAB and Psychtoolbox
parent: Sending event codes
grand_parent: Lab guide
nav_order: 3
---

# Event codes from MATLAB and Psychtoolbox

MATLAB talks to the EventExchanger through the **EventExchanger .NET library** ([github.com/markspan/EventExchanger](https://github.com/markspan/EventExchanger)). It needs three files in your experiment folder:

- `EventExchanger.dll`
- `HidSharp.dll`
- `HidSharp.DeviceHelpers.dll`

> **TODO:** confirm the class and method names of the library installed on the lab PCs. The README uses `ID.EventExchanger` with `PulseLines`; the demo script in the repository uses `ID.EventExchangerLister` with `PulseEvent`. The code below follows the README and the current source.

## Open the device

```matlab
function EE = openEventExchanger(serialNumber)
% OPENEVENTEXCHANGER  Load the EventExchanger .NET library and open an EVT-2.
%   EE = openEventExchanger()            opens the first EventExchanger found.
%   EE = openEventExchanger('11007')     opens the device with that serial number,
%                                        for PCs with more than one EVT device.
%   The three DLLs must be in the current folder.

    warning('off', 'MATLAB:NET:AddAssembly:nameConflict');
    NET.addAssembly(fullfile(pwd, 'EventExchanger.dll'));
    warning('on', 'MATLAB:NET:AddAssembly:nameConflict');

    EE = ID.EventExchanger;
    if nargin < 1
        EE.Start();
    else
        EE.Start(serialNumber);
    end
    EE.SetLines(uint8(0));   % start with all lines low
end
```

## Send a code right after the flip

```matlab
% --- setup ---------------------------------------------------------------
EE  = openEventExchanger();
PULSE_MS = 10;              % >= two full samples at your sampling rate; see 'Designing event codes'

[win, rect] = PsychImaging('OpenWindow', max(Screen('Screens')), 0);
ifi = Screen('GetFlipInterval', win);            % ~0.00833 s at 120 Hz
Priority(MaxPriority(win));

% --- one trial -----------------------------------------------------------
DrawFormattedText(win, '+', 'center', 'center', 255);
vbl = Screen('Flip', win);                       % fixation on

DrawFormattedText(win, targetText, 'center', 'center', 255);
% Show the target 500 ms after the fixation, on a frame boundary:
tOnset = Screen('Flip', win, vbl + 0.500 - 0.5 * ifi);
EE.PulseLines(uint8(targetCode), PULSE_MS);      % code follows the flip at once

% ... collect the response, then for example:
EE.PulseLines(uint8(responseCode), PULSE_MS);

% --- cleanup -------------------------------------------------------------
EE.SetLines(uint8(0));
Priority(0);
sca;
```

Points to note:

- **Send after `Screen('Flip')`.** `Flip` returns when the new image has started to appear, so a code sent on the next line is as close to the stimulus as software can get.
- **Plan in frames.** At 120 Hz one frame is 8.33 ms. Ask for a flip half a frame before the moment you want (`- 0.5 * ifi`) so it is not one frame late.
- **Keep the sync tests on.** `Screen('Preference', 'SkipSyncTests', 1)` is fine while you write your code on a laptop, but not for data collection: without the tests, Psychtoolbox cannot promise that `Flip` times are right.
- **Store `tOnset`** in your behavioural output, together with the code you sent.

## Reading a button box

The library can also wait for input lines, for example from a button box:

```matlab
% Wait up to 2000 ms for button 1 or 2 (bit mask 0b00000011 = 3).
result = EE.WaitForDigEvents(uint8(3), 2000);
```

> **TODO:** describe the return value of `WaitForDigEvents` (format of the string), and which device to open for the button box.

## Alternative: pyevt through MATLAB's Python interface

MATLAB can call Python packages directly. If pyevt is installed in the Python that MATLAB uses (`pyenv`), this works without the DLLs:

```matlab
evt = py.pyevt.EventExchanger();
evt.attach_name("EventExchanger");
evt.pulse_lines(int32(targetCode), int32(10));
```

> **TODO:** is this set up on the lab PCs, and is it the preferred route?

## Further reading

- [Psychtoolbox](http://psychtoolbox.org/)
- [EventExchanger library](https://markspan.github.io/EventExchanger/)
