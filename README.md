# ABB Robot Descriptions

<p align="center">
  <img src="docs/images/irb_120_3_0_6.png" width="640" alt="ABB IRB 120 shown in RViz">
</p>

<p align="center">
  <a href="https://github.com/sshaizkhan/abb_robot_descriptions/actions/workflows/ci.yml"><img src="https://github.com/sshaizkhan/abb_robot_descriptions/actions/workflows/ci.yml/badge.svg?branch=master" alt="CI"></a>
  <a href="https://docs.ros.org/en/humble/"><img src="https://img.shields.io/badge/ROS_2-Humble_|_Jazzy-blue" alt="ROS 2 Humble and Jazzy"></a>
  <a href="#license"><img src="https://img.shields.io/badge/license-BSD--3--Clause_|_Apache--2.0-blue" alt="License: BSD-3-Clause and Apache-2.0"></a>
</p>

**ROS 2 URDF/xacro descriptions of 26 ABB robots**, from the small IRB 120 to the IRB 7600, with the CRB 15000 GoFa.
Each has visual and collision meshes and joint limits. A launch file shows them in RViz, with a slider for every joint.

## What you get

- **Open licenses only.** Every model comes from an openly licensed ROS package. [THIRD_PARTY.md](THIRD_PARTY.md) names
  the source, the authors and the license of each one.
- **Two files per robot.** A complete URDF to look at, and a macro to put the robot into your own cell.
- **One convention for all models.** Links and joints are numbered from the base (`joint_1`, `joint_2`, ...), tools go on
  `tool0`, and a prefix keeps several robots apart.
- **Meshes that stay small.** Simplified and stored compressed: about 14 MB to download, 48 MB on disk.
- **Checked models.** [CI](.github/workflows/ci.yml) tests every model: the links form one tree, the meshes are complete,
  the collision meshes fit the visual ones, and the main joints turn in the [directions below](#joint-directions).

## Quick start

You need [ROS 2 Humble](https://docs.ros.org/en/humble/Installation.html) or
[Jazzy](https://docs.ros.org/en/jazzy/Installation.html), git and gzip.

```bash
mkdir -p ~/ros2_ws/src && cd ~/ros2_ws/src
git clone https://github.com/sshaizkhan/abb_robot_descriptions.git
(cd abb_robot_descriptions && scripts/setup-git-filters.sh)
```

> [!IMPORTANT]
> Do not skip `setup-git-filters.sh`. The visual meshes (`*.dae`) are stored gzip-compressed, and RViz cannot read them
> until this script has registered the `daegz` git filter and unpacked them. Run it once, right after cloning and from
> inside the clone: it checks out all files again, so uncommitted changes are lost.

```bash
cd ~/ros2_ws
source /opt/ros/$ROS_DISTRO/setup.bash # humble or jazzy
rosdep install --from-paths src --ignore-src -y
colcon build --symlink-install --packages-select abb_robot_descriptions
source install/setup.bash
ros2 launch abb_robot_descriptions view_robot.launch.py description_file:=irb_120_3_0_6.urdf.xacro
```

RViz opens, with a window that has one slider per joint.

| Launch argument | Default | Meaning |
|---|---|---|
| `description_file` | `irb_120_3_0_6.urdf.xacro` | Name from the [model list](#models) plus `.urdf.xacro` |
| `prefix` | empty | Prefix for all link and joint names |

## Use a robot in your own xacro

```xml
<xacro:include filename="$(find abb_robot_descriptions)/urdf/irb_120_3_0_6_macro.xacro"/>

<link name="world"/>
<xacro:irb_120_3_0_6 prefix="left_" parent="world">
  <origin xyz="0 0 0" rpy="0 0 0"/>
</xacro:irb_120_3_0_6>
```

Attach tools to `<prefix>tool0`, here `left_tool0`. Add `<exec_depend>abb_robot_descriptions</exec_depend>` to your
`package.xml`.

## Joint directions

Joints turn the way the robot controller counts them:

| Joint | Positive direction |
|---|---|
| `joint_1` | Turns the arm counter-clockwise, seen from above |
| `joint_2` | Leans the arm forward |
| `joint_3` | Lowers the forearm |
| `joint_5` | Lowers the tool |

The painting robot `irb_5400` has a hollow wrist: its last three joints all roll.

## Models

<details>
<summary><b>All 26 models</b></summary>

| Robot | Name | Joints |
|---|---|--:|
| ABB CRB 15000-5/0.95 GoFa | `crb_15000` | 6 |
| ABB CRB 15000-12/1.27 GoFa | `crb_15000_gofa_12` | 6 |
| ABB IRB 1200-5/0.9 | `irb_1200_5_0_9` | 6 |
| ABB IRB 1200-7/0.7 | `irb_1200_7_0_7` | 6 |
| ABB IRB 120-3/0.6 | `irb_120_3_0_6` | 6 |
| ABB IRB 120T-3/0.6 | `irb_120t_3_0_6` | 6 |
| ABB IRB 1600-10/1.45 | `irb_1600_10_1_45` | 6 |
| ABB IRB 1600-6/1.2 | `irb_1600_6_1_2` | 6 |
| ABB IRB 1600-8/1.45 | `irb_1600_8_1_45` | 6 |
| ABB IRB 2400-12/1.55 | `irb_2400_12_1_55` | 6 |
| ABB IRB 2600-12/1.65 | `irb_2600_12_1_65` | 6 |
| ABB IRB 2600-12/1.85 | `irb_2600_12_1_85` | 6 |
| ABB IRB 4400/L30-2.43 | `irb_4400_l30_2_43` | 6 |
| ABB IRB 4600-20/2.50 | `irb_4600_20_2_50` | 6 |
| ABB IRB 4600-40/2.55 | `irb_4600_40_2_55` | 6 |
| ABB IRB 4600-60/2.05 | `irb_4600_60_2_05` | 6 |
| ABB IRB 52-7/1.2 | `irb_52_7_1_2` | 6 |
| ABB IRB 52-7/1.45 | `irb_52_7_1_45` | 6 |
| ABB IRB 5400 | `irb_5400` | 6 |
| ABB IRB 6600-225/2.55 | `irb_6600_225_2_55` | 6 |
| ABB IRB 6640-185/2.8 | `irb_6640_185_2_8` | 6 |
| ABB IRB 6650S-125/3.5 | `irb_6650s_125_3_5` | 6 |
| ABB IRB 6650S-90/3.9 | `irb_6650s_90_3_9` | 6 |
| ABB IRB 6700-200/2.60 | `irb_6700_200_2_60` | 6 |
| ABB IRB 6700-235/2.65 | `irb_6700_235_2_65` | 6 |
| ABB IRB 7600-150/3.5 | `irb_7600_150_3_5` | 6 |

</details>

## Layout

| Path | Contents |
|---|---|
| `urdf/<model>.urdf.xacro` | Complete robot, fixed to `world` |
| `urdf/<model>_macro.xacro` | Macro to include in another xacro |
| `config/<model>/joint_limits.yaml` | Joint limits in radians and rad/s |
| `meshes/<model>/visual/` | Coloured COLLADA meshes, in millimetres |
| `meshes/<model>/collision/` | Convex STL meshes, in millimetres |
| `launch/`, `rviz/` | Launch file and RViz settings |
| `catalog.yaml`, `images/` | Name, payload, reach and picture of every model, for the [assistant](#related-projects) |
| `LICENSES/` | Texts of the licenses of the models |
| `scripts/` | Git filter setup |
| `test/` | Test of the joint directions |

## Limitations

- **6 models have rods or balancers beside the arm** (`irb_2400_12_1_55`, `irb_5400`, `irb_6600_225_2_55`, `irb_6640_185_2_8`, `irb_6700_200_2_60`, `irb_6700_235_2_65`). They follow
  a joint of the arm through mimic joints, which is close to the real motion but not exact. Leave these joints out of controllers.
- **`irb_5400` has seven moving joints for six axes.** `joint_5b` follows `joint_5` in the hollow wrist.
- **`irb_6640_185_2_8` and `irb_7600_150_3_5`**: compare the balancer with the real robot before you check collisions near it.
- **Collision meshes are convex hulls.** They are a little larger than the links, and close hollows.
- **No inertial data.** The models suit visualization and kinematics, not dynamics simulation.

## Contributing

CI runs the checks of the [Robot Description Setup Assistant](https://github.com/sshaizkhan/robot-description-setup-assistant)
on every pull request. To run them yourself, build the package, clone the assistant next to it and run from `~/ros2_ws`:

```bash
git clone https://github.com/sshaizkhan/robot-description-setup-assistant.git ~/rdsa
~/rdsa/tools/robot_check/check.sh src/abb_robot_descriptions 25
```

- **A new model needs an open license.** Add its source, authors and license to [THIRD_PARTY.md](THIRD_PARTY.md). Models
  taken from simulation software, or CAD files from the manufacturer without written permission, cannot be accepted.
- Commit meshes only from a clone in which `scripts/setup-git-filters.sh` has run, so that git stores them compressed. Run
  it before you change any file.
- Keep the committed files below 25 MB in total and 5 MB each. Git keeps every version of a mesh, so simplify it before
  the first commit. The check looks at the last commit.
- A new robot also needs a row in the [model list](#models), an entry in `catalog.yaml` and a picture in `images/`.
  The [format of the catalog](https://github.com/sshaizkhan/robot-description-setup-assistant/blob/master/docs/catalog.md)
  is documented in the assistant. A test compares all three with the files.

## Related projects

[Robot Description Setup Assistant](https://github.com/sshaizkhan/robot-description-setup-assistant) shows these robots in
the browser, in 3D, together with Universal Robots arms and Robotiq grippers. The sibling packages work the same way:

| Package | Models |
|---|--:|
| **ABB** (this one) | 26 |
| [FANUC](https://github.com/sshaizkhan/fanuc_robot_descriptions) | 39 |
| [KUKA](https://github.com/sshaizkhan/kuka_robot_descriptions) | 56 |
| [Yaskawa Motoman](https://github.com/sshaizkhan/yaskawa_robot_descriptions) | 47 |

## License

The models were converted from [ros-industrial/abb](https://github.com/ros-industrial/abb)
and keep the license of their source, [Apache License 2.0](LICENSES/Apache-2.0.txt). [THIRD_PARTY.md](THIRD_PARTY.md)
lists it for every model, with the authors and the changes made here. This package's own files are under the
[BSD 3-Clause License](LICENSE).

ABB product names are trademarks of their owner.
This project is not affiliated with or endorsed by ABB.
