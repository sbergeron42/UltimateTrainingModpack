# Switch performance overlay

[PR 792](https://github.com/jugeeya/UltimateTrainingModpack/pull/792), build 2e1ea58, Ultimate 13.0.5. Physical Switch with Tesla Status Monitor 1.3.2 in Mini mode, enabled after entering Training. Starting Smash with the overlay already running produced one startup abort in SetPerformanceConfiguration. The cause was not isolated. The successful launch and four passes used the same PR binary.

Status Monitor shows CPU, GPU, memory, temperature, power and fan readings in the upper left. This setup did not provide its FPS row. The separate ssbu_frame_timer 0.7.2 plugin recorded game loop starts and simulation durations against the 19.2 MHz Switch clock throughout each pass. A loop represents a game frame. HDMI presentation and GPU completion are not measured directly.

Snake and three stationary Charizards on the Training stage. After two warm-up grenades, reset positions before each pass. Meter on, off, off, on. Each pass targeted 30 seconds and eight neutral B inputs starting at 1 second and spaced 3.6 seconds apart. Actual knockback and hit counts vary. The raw clips for the first on and off runs are silent HDMI footage sampled at variable cadence and encoded at 30 fps. Capture latency and duplicated video frames make them unsuitable for counting game frames.

- runs.csv contains per-pass and pooled statistics. Button times record host dispatch relative to the start of the run.
- timings.csv lists consecutive game loop intervals, tick counts and simulated work duration. Percentiles use the nearest sorted index.
- cadence.csv uses 60 divided by elapsed Switch time for every sliding window of 60 consecutive intervals. This smooths short-term jitter, so inspect individual intervals as well.
