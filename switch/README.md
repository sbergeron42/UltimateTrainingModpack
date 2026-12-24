# Switch capture notes

[PR 792](https://github.com/jugeeya/UltimateTrainingModpack/pull/792) on a physical Switch running Ultimate 13.0.5. [CI build 2e1ea58](https://github.com/jugeeya/UltimateTrainingModpack/actions/runs/51652417847), NRO SHA-256 d2190212624f453579b93a9a0a4ff9bcabea33a0eda410074529dbf99e1dcfaa.

## Reading the clips

The demo is a real-time HDMI capture. Each step video shows a baseline and one HDMI still per input or pause check at four samples per second. The labels below the game show the cumulative ZL count, input and game simulation counter. CSV capture indices include the baseline and the extra hold sample after jab step 3. The counter delta is relative to the preceding sample. Time in seconds is elapsed host time. A black box covers the top-left notification area to protect friends' privacy. No audio is included.

![Color key](key.png)

Each row contains 60 cell centers classified from the captured pixels. G is green, B blue, R red, W white, Y yellow, P purple and _ empty. The rows stop growing after ten simultaneous green frames. For neutral air, skip four jump steps. For down air, skip three jump steps and omit P1 white frames from the attack clock. Compare red cells to [Snake frame data](https://ultimateframedata.com/snake). Shield advantage is the CPU's first actionable frame minus Snake's.

## Timing

The timer plugin (ssbu_frame_timer 0.7.2) records the interval between game loop starts from the 19.2 MHz system clock and the number and total duration of simulation ticks in each interval. Only consecutive records count. Runs use the same plugin and PR build. The two final rows of runs.csv pool intervals by meter setting. Percentiles use the nearest index in sorted samples. Button times are host dispatch times relative to starting each recording. The video demo is separate from timing. This short workload cannot establish the cost on every stage or fighter combination.

