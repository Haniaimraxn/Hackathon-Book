---
title: Forward and Inverse Kinematics
sidebar_position: 1
description: Understanding the mathematics of robotic movement and positioning
---

# Forward and Inverse Kinematics

## Learning Objectives

By the end of this lesson, you will be able to:
- Define forward and inverse kinematics in robotics
- Understand the mathematical foundations of kinematic equations
- Apply forward kinematics to determine end-effector position
- Apply inverse kinematics to determine joint angles for desired positions
- Recognize practical applications of kinematics in humanoid robots

## Introduction

Kinematics is the study of motion without considering the forces that cause it. In robotics, kinematics is fundamental to understanding how a robot's joints and links work together to move its end-effector (typically a hand or tool) to specific positions and orientations in space.

### Forward Kinematics

Forward kinematics is the process of calculating the position and orientation of the end-effector based on known joint angles and link lengths. Given the configuration of the robot's joints, forward kinematics determines where the end-effector is located in space.

### Inverse Kinematics

Inverse kinematics is the reverse process: given a desired position and orientation of the end-effector, determine the joint angles required to achieve that configuration. This is often more challenging than forward kinematics and may have multiple solutions or no solution at all.

## Mathematical Foundations

### Denavit-Hartenberg (DH) Parameters

The Denavit-Hartenberg convention is a widely used method for defining the coordinate frames on the links of a robot manipulator. Each joint has four parameters:
- θ (theta): Joint angle
- d: Joint offset
- r (or a): Link length
- α (alpha): Link twist

These parameters define the transformation between consecutive coordinate frames.

### Transformation Matrices

Homogeneous transformation matrices represent the position and orientation of one coordinate frame relative to another. A 4x4 transformation matrix combines rotation and translation:

```
T = [R  P]
    [0  1]
```

Where R is a 3x3 rotation matrix and P is a 3x1 position vector.

## Forward Kinematics Example

For a simple 2-link planar manipulator:
1. Define coordinate frames using DH parameters
2. Calculate transformation from joint 0 to joint 1 (T₀₁)
3. Calculate transformation from joint 1 to joint 2 (T₁₂)
4. Overall transformation: T₀₂ = T₀₁ × T₁₂
5. The end-effector position is the (x, y) coordinates from the resulting transformation matrix

## Inverse Kinematics Example

For the same 2-link manipulator, to reach a desired position (x_d, y_d):
1. Calculate the distance from the origin to the desired position
2. Use the law of cosines to determine the second joint angle
3. Use geometric relationships to determine the first joint angle

## Applications in Humanoid Robots

### Limb Control

Humanoid robots use both forward and inverse kinematics to control their arms and legs. For example, to reach for an object, the robot uses inverse kinematics to determine the required joint angles of the arm.

### Walking Gait

During walking, inverse kinematics determines how the hip, knee, and ankle joints should move to follow a desired trajectory for the foot.

### Balance

To maintain balance, humanoid robots use forward kinematics to predict where their center of mass will be based on current joint configurations.

## Hands-on Exercise

In this exercise, you will implement basic forward kinematics for a 2-link planar robot:

1. Create a Python script that accepts two joint angles
2. Calculate and display the end-effector position
3. Visualize the robot configuration with matplotlib

Sample Python code structure:
```python
import math
import matplotlib.pyplot as plt

def forward_kinematics(link1_length, link2_length, angle1, angle2):
    # Calculate end-effector position
    x = link1_length * math.cos(angle1) + link2_length * math.cos(angle1 + angle2)
    y = link1_length * math.sin(angle1) + link2_length * math.sin(angle1 + angle2)
    return x, y

# Example usage
l1, l2 = 5, 4  # link lengths
a1, a2 = math.pi/4, math.pi/6  # joint angles in radians

end_x, end_y = forward_kinematics(l1, l2, a1, a2)
print(f"End-effector position: ({end_x:.2f}, {end_y:.2f})")

# Plot the robot
plt.figure(figsize=(8, 6))
plt.plot([0, l1*math.cos(a1), end_x], [0, l1*math.sin(a1), end_y], 'o-', linewidth=3, markersize=10)
plt.grid(True)
plt.axis('equal')
plt.title('2-Link Planar Robot Configuration')
plt.xlabel('X')
plt.ylabel('Y')
plt.show()
```

## Summary

Forward and inverse kinematics are fundamental to robotic control. Understanding these concepts is crucial for developing humanoid robots that can perform tasks requiring precise positioning. Forward kinematics calculates end-effector position from joint angles, while inverse kinematics determines joint angles from desired end-effector position.

## Key Terms
- Forward Kinematics: Calculating end-effector position from joint angles
- Inverse Kinematics: Calculating joint angles from desired end-effector position
- Denavit-Hartenberg Parameters: Convention for defining coordinate frames in robotic manipulators
- Transformation Matrix: Mathematical representation of position and orientation between coordinate frames
- End-effector: The tool or hand at the end of a robotic arm

## Navigation
[Previous Chapter: Introduction to Physical AI](../intro.md) | [Next Lesson: Coordinate Systems and Transformations](../lesson-2-coordinate-systems-and-transformations.md)