# Live FPS on Switch

Ultimate 13.0.5, PR #792 build 2e1ea58. SaltyNX 2.1.5 supplied live FPS to Tesla Status Monitor 1.3.2 in Mini mode. Look for FPS below FAN in the upper left. The standalone counter view was blank. The readings in these videos are part of the HDMI signal.

Snake against three stationary Squirtles on the Training stage. Two warm-up throws, then on1, off1, off2 and on2. Positions reset before every pass. Eight neutral B inputs per pass, starting one second in and spaced 3.6 seconds apart. Opponent choice differs from the earlier Charizard comparison. Compare on and off within this set. Knockback and hits varied.

- Each MP4 is a silent 30 fps encode of roughly 31 seconds of variable-cadence HDMI capture during the corresponding 30-second timing run. Capture delay and repeated frames prevent frame-by-frame alignment with timer data.
- The decoded PNGs show the FPS row sampled from each encoded video at frames 0 and 7 of each 15-frame block. Read left to right, eight samples per row. Repeated values reflect the overlay refresh rate. These samples are for checking visible readings, not calculating average FPS.
- runs.csv includes host input dispatch times and pooled results. timings.csv lists every consecutive game loop interval measured by ssbu_frame_timer 0.7.2 using the Switch system clock at 19.2 MHz. There were no missing records. Two ticks occurred in a single interval near the first grenade input in on1, off2 and on2.
- cadence.csv gives 60 divided by elapsed seconds over sliding windows of 60 game loop intervals. This measures game loop cadence separately from the on-screen FPS estimate.
