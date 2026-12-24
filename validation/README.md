# Frame meter test notes

[PR 792](https://github.com/jugeeya/UltimateTrainingModpack/pull/792) on Ultimate 13.0.5 in local Eden. Presentation data is specific to this PC. No Switch results are implied.

## Frame advance

Use Training → Other Settings → Speed → 1 Frame (Press ZL). Enable Frame Meter, Hitbox Visualization and Input Display Status. The clips play the captured steps back at four images per second. Each image is the game window after a separate input pulse, with the step number added below the game. The extra pause control has the same step number as its predecessor. The input helper is a local Eden TAS build that supports combining ZL with attack or jump. The plugin is the unchanged CI artifact.

Each CSV row records the center color of each of the 60 cells per row in the corresponding PNG capture. Time is elapsed wall time, not simulation time. The first sample records the baseline, which can contain the last exchange. The meter holds after ten consecutive green pairs and starts again at column 1. Read B as busy, R as active, G as actionable or holding shield, W as stopped or frozen contact, P as shieldstun, Y as hitstun and _ as blank. The replay and CSV describe the same observation. Reference windows come from [Ultimate Frame Data for Snake](https://ultimateframedata.com/snake). The hitbox overlay is a visual cross-check and its effects can persist past an active window.

## Performance method

AMD Ryzen 5 3600, GeForce RTX 2060, Vulkan, normal speed with a 60 FPS game cap. Snake vs three stationary CPUs on the Training stage. Hitbox Visualization off. The meter always tracks P1 and the first CPU. The grenade is a source of load, not a tracked fighter hitbox. After warm-up, reset before each pass and input neutral B four times at approximately 1.0, 4.6, 8.2 and 11.8 seconds. Enemy positions and damage can diverge after explosions.

PresentMon 2.6.1 captured the Eden PID for 16 seconds per pass with v1 metrics and GPU, display and input tracking disabled. No video recording during timed passes. The timing files contain positive msBetweenPresents samples from the dominant swap chain in capture order. FPS is 1000 divided by mean interval. Quantiles are sorted observations at zero-based floor(q × count). The on/off rows pool intervals within each build. This measures host presentation cadence, not simulation speed, exclusive plugin CPU cost, or Switch hardware performance.

## Builds and controls

- [2e1ea58](https://github.com/jugeeya/UltimateTrainingModpack/actions/runs/51652417847) is the build for all four single-step clips, the speed and shield stills, and the three-Yoshi performance series. NRO SHA-256 is D2190212624F453579B93A9A0A4FF9BCABEA33A0EDA410074529DBF99E1DCFAA.
- [bece610](https://github.com/jugeeya/UltimateTrainingModpack/actions/runs/51651042312) is the three-Wolf performance series.
- [c23f7b9](https://github.com/jugeeya/UltimateTrainingModpack/actions/runs/51649207529) is the three-Sheik performance series, the menu-to-grenades video and the before-dair clip. The before clip uses Sheik, so only compare the frozen-hitbox behavior, not the number of hits.
- Sheik and Yoshi ran on/off/off/on. Wolf ran off/on/on/off. Each build kept its CPU character constant across modes. Use the summary files for individual runs, including the outliers. Each timings file contains the observed intervals, in milliseconds.

The jab clip includes one wait after step 3. For neutral air, four jump inputs precede the first aerial input at step 5. For down air, three jump inputs precede down + attack at step 4. Count only advancing animation frames when comparing the red cells to a move chart. Leave the white cells in place when reading actual elapsed game updates. One input drives each step, even when both rows are frozen.

The most recent traces can be checked with Python 3 by running verify.py in this directory. This checks the decoded color histories, not the game engine independently. The clips show the source HUD, including the status, hitbox effects and damage readouts.
