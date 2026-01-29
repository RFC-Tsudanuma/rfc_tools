# rfc_tools
A package containing simple tools used by RFC-Tsudanuma.

## detected_object_filter
Detected objects flowing into `/booster_vision/detection` differ in size and come with labels, which makes visualization using tools like PlotJuggler somewhat cumbersome. To resolve this, this tool provides a function to publish objects with a specific label to a designated topic.

### Usage

Example: `ros2 run rfc_tools detected_object_filter -- ball`

**Arguments**

- **First Argument**
  - Specifies which object to filter. You can select one of the following four options: `ball`, `ally`, `opponent`, or `goalpost`.
  - Unless `ball` is selected, `vision_interface.Detections` will be published to the filtered topic. Only when `ball` is selected, `vision_interface.DetectedObject` will be directly published to the filtered topic.
  - ex: `ros2 run rfc_tools detected_object_filter -- ally`

### Options List
- `--sim_taget_id` (Sim only): Specifies the ID. This option determines which robot's topic to target when running in the simulator.
  - ex: `--sim_taget_id 1`
- `--pub_topic`: Specifies the topic to which the filtered objects are published. The default value is `/filtered_detection`.
  - ex: `--pub_topic /detected_ball`
- `--pub_true_topic` (Sim only): Specifies the topic to which the ground truth objects received from the simulator are published. The default value is `filtered_true_detection`.
  - ex: `--pub_true_topic /detected_true_ball`


## monitor_battery
A node for monitoring the remaining battery capacity of the booster-T1 robot. When executed, the remaining battery level is printed at regular intervals.

### Usage
`ros2 run rfc_tools monitor_battery`


## monitor_loco_api_rep
A node that prints the responses returned by the booster-T1 robot's locomotion API.

### Usage
`ros2 run rfc_tools monitor_loco_api_rep`