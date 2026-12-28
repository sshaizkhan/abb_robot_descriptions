"""Check that every joint turns the way the robot controller counts it.

On ABB arms joint 1 counts positive counter-clockwise seen from above, joints 2 and 3 as the arm
goes down and joint 5 as the tool goes down. With a joint the wrong way round, limits and joint
states are mirrored.

The Robot Description Setup Assistant runs this, and has the module "models":
tools/robot_check/check.sh in that repository.
"""
from models import every_model, joint_axes


@every_model
def test_joint_directions(model, args):
    axes, tool = joint_axes(model, args)
    assert axes["joint_1"][2] > 0.99, "joint_1 must turn about the vertical, upwards"
    assert axes["joint_2"][1] > 0.99, "joint_2 must lean the arm forward"
    assert axes["joint_3"][1] > 0.99, "joint_3 must lower the forearm"
    if model != "irb_5400":  # Hollow painting wrist: its three joints all roll.
        assert axes["joint_5"][1] > 0.99, "joint_5 must lower the tool"
    assert axes["joint_6"] @ tool[:3, 2] > 0.99, "joint_6 must turn about tool0's z axis"
