---
title: "DH Parameters for Robot Modeling"
sidebar_position: 3
description: "Understanding the Denavit-Hartenberg convention for modeling robot kinematics"
---

# DH Parameters for Robot Modeling

## Learning Objectives

By the end of this lesson, you will be able to:
- Explain the Denavit-Hartenberg (DH) convention for robot modeling
- Assign coordinate frames to robot links using DH rules
- Determine DH parameters for a given robot
- Create transformation matrices using DH parameters
- Apply DH parameters to model humanoid robot limbs

## Introduction

The Denavit-Hartenberg (DH) convention is a widely accepted method for defining the coordinate frames on the links of a robot manipulator. Developed by Jacques Denavit and Richard Hartenberg in 1955, this convention provides a systematic way to describe the geometry of a robot's kinematic chain using four parameters per joint.

The DH convention is particularly valuable because it reduces the number of parameters needed to describe a robot's kinematic structure from 12-18 (for a general 6-DOF manipulator) to just 4 per joint. This simplification makes it much more manageable to perform forward and inverse kinematic calculations.

## DH Parameter Definition

Each joint in the kinematic chain has four associated DH parameters:

1. **θ (theta)**: Joint angle - the rotation of one coordinate frame relative to the previous one around the common z-axis. This is the variable for revolute joints.

2. **d (distance)**: Joint offset - the translation along the common z-axis from one coordinate frame to the next. This is the variable for prismatic joints.

3. **a (link length)**: The translation along the x-axis from one z-axis to the next z-axis. This is a constant for a given robot.

4. **α (alpha)**: Link twist - the rotation around the x-axis from one z-axis to the next z-axis. This is a constant for a given robot.

## DH Frame Assignment Rules

To properly assign DH coordinate frames, follow these systematic rules:

### Step 1: Locate and Number the Joints
- Number joints 1 through n (where n is the number of joints)
- Assign joint variables θ₁ to θₙ for revolute joints (or d₁ to dₙ for prismatic joints)

### Step 2: Assign z-Axes
- Assign z₀ along the axis of motion of joint 1
- Assign z₁ along the axis of motion of joint 2
- Continue for all joints

### Step 3: Assign x-Axes
- x₀ = z₀ × z₁ (if z₀ and z₁ are parallel, assign x₀ in any convenient direction perpendicular to z₀)
- x₁ is along the common normal from z₁ to z₂
- xₙ (if zₙ and zₙ₊₁ are parallel) along the common normal to both axes, pointing from zₙ to zₙ₊₁
- If zₙ and zₙ₊₁ intersect, xₙ = zₙ × zₙ₊₁

### Step 4: Assign y-Axes
- Use the right-hand rule: yᵢ = zᵢ × xᵢ

### Step 5: Create a Table of DH Parameters
- For each link i, determine the four parameters: aᵢ, αᵢ, dᵢ, θᵢ

## DH Transformation Matrix

The transformation from frame i-1 to frame i using DH parameters is:

```
T_i-1_i = [cos(θᵢ)   -sin(θᵢ)*cos(αᵢ)   sin(θᵢ)*sin(αᵢ)   aᵢ*cos(θᵢ)]
          [sin(θᵢ)    cos(θᵢ)*cos(αᵢ)  -cos(θᵢ)*sin(αᵢ)   aᵢ*sin(θᵢ)]
          [0          sin(αᵢ)           cos(αᵢ)           dᵢ       ]
          [0          0                 0                 1        ]
```

The complete transformation from base to end-effector is the product of all individual transformations:
```
T_0^n = T_0^1 * T_1^2 * ... * T_n-1^n
```

## Example: 3-DOF Planar Manipulator

Let's consider a simple 3-DOF planar manipulator:

Joint 1: Revolute (rotating in the z=0 plane)
- z₀: along world z-axis
- z₁: along joint 1 z-axis
- x₁: from z₀ to z₁ along the direction of the first link
- θ₁: variable
- d₁: 0 (no offset along z)
- a₁: length of first link
- α₁: 0 (both z-axes parallel)

Joint 2: Revolute
- z₂: parallel to z₁ (still in the same plane)
- x₂: along second link
- θ₂: variable
- d₂: 0
- a₂: length of second link
- α₂: 0

Joint 3: Revolute
- z₃: parallel to z₁ and z₂
- x₃: along third link
- θ₃: variable
- d₃: 0
- a₃: length of third link
- α₃: 0

## DH Parameters in Humanoid Robots

### Limb Modeling

The DH convention is used to model humanoid robot limbs, such as:
- Arms: From shoulder to hand
- Legs: From hip to foot
- Spine: For upper body movements

### Advantages in Humanoid Robots

- Provides a consistent framework for modeling complex kinematic chains
- Enables reuse of kinematic solutions across similar limbs
- Facilitates the development of general-purpose inverse kinematics solvers

### Limitations

- Cannot model all possible joint configurations (e.g., certain types of parallel mechanisms)
- Can become complex for redundant manipulators
- May require multiple DH models for different parts of a humanoid robot

## Applications in Humanoid Robots

### Motion Planning

DH parameters enable accurate modeling of limb kinematics, which is essential for planning complex movements like walking, reaching, or object manipulation.

### Control Systems

The mathematical models derived from DH parameters are used in control systems to command precise movements.

### Simulation

DH models are used in simulation environments to test robot movements before implementing them on the physical robot.

## Hands-on Exercise

In this exercise, you will model a simple 2-DOF planar manipulator using DH parameters:

1. Create a Python script to calculate DH parameters for the manipulator
2. Implement forward kinematics using the DH transformation matrices
3. Visualize the workspace of the manipulator

Sample Python code structure:

```python
import numpy as np
import matplotlib.pyplot as plt

class DHRobot:
    def __init__(self, dh_params):
        """
        Initialize robot with DH parameters
        dh_params: list of tuples (a, alpha, d, theta) for each joint
        """
        self.dh_params = dh_params
    
    def dh_transform(self, a, alpha, d, theta):
        """Calculate DH transformation matrix"""
        return np.array([
            [np.cos(theta), -np.sin(theta)*np.cos(alpha), np.sin(theta)*np.sin(alpha), a*np.cos(theta)],
            [np.sin(theta), np.cos(theta)*np.cos(alpha), -np.cos(theta)*np.sin(alpha), a*np.sin(theta)],
            [0, np.sin(alpha), np.cos(alpha), d],
            [0, 0, 0, 1]
        ])
    
    def forward_kinematics(self, joint_angles):
        """
        Calculate forward kinematics using DH parameters
        joint_angles: list of joint angles (for revolute joints)
        """
        # Update theta values in DH parameters
        current_transform = np.eye(4)
        transforms = [current_transform]
        
        for i, angle in enumerate(joint_angles):
            a, alpha, d, _ = self.dh_params[i]
            T = self.dh_transform(a, alpha, d, angle)
            current_transform = current_transform @ T
            transforms.append(current_transform)
        
        return current_transform, transforms

# Example: 2-DOF planar manipulator
# a1=5, a2=4 (link lengths), alpha and d are 0 for all joints
dh_params = [
    (5.0, 0.0, 0.0, 0.0),  # Joint 1: a=5, alpha=0, d=0, theta will be variable
    (4.0, 0.0, 0.0, 0.0),  # Joint 2: a=4, alpha=0, d=0, theta will be variable
]

robot = DHRobot(dh_params)

# Calculate forward kinematics for specific joint angles
joint_angles = [np.pi/4, np.pi/6]  # 45 and 30 degrees
final_transform, all_transforms = robot.forward_kinematics(joint_angles)

# Extract end-effector position
end_effector_pos = final_transform[:2, 3]  # Only x,y coordinates
print(f"End-effector position: ({end_effector_pos[0]:.2f}, {end_effector_pos[1]:.2f})")

# Visualize the robot configuration
plt.figure(figsize=(10, 6))

# Plot the robot
points_x = [0]
points_y = [0]
for i in range(1, len(all_transforms)):
    pos = all_transforms[i][:2, 3]
    points_x.append(pos[0])
    points_y.append(pos[1])

plt.plot(points_x, points_y, 'o-', linewidth=3, markersize=8, label='Robot Links')
plt.scatter(points_x, points_y, s=100, zorder=5)

plt.grid(True)
plt.axis('equal')
plt.title(f'2-DOF Planar Manipulator (θ₁={joint_angles[0]:.2f}, θ₂={joint_angles[1]:.2f})')
plt.xlabel('X')
plt.ylabel('Y')
plt.legend()
plt.show()
```

## Summary

The Denavit-Hartenberg convention provides a systematic approach to modeling robot kinematics by defining coordinate frames and parameters for each joint. This approach simplifies the representation of complex robotic systems and enables precise mathematical modeling of their movements. For humanoid robots, DH parameters are essential for understanding and controlling the kinematic chains of their limbs.

## Key Terms
- Denavit-Hartenberg (DH) Convention: Systematic method for assigning coordinate frames to robot links
- Joint Angle (θ): Rotation of coordinate frame around the z-axis
- Joint Offset (d): Translation along the z-axis
- Link Length (a): Translation along the x-axis between z-axes
- Link Twist (α): Rotation around the x-axis between z-axes
- Forward Kinematics: Calculating end-effector position from joint angles using DH parameters

## Navigation
[Previous Lesson: Coordinate Systems and Transformations](../lesson-2-coordinate-systems-and-transformations.md) | [Next Chapter: Sensors and Perception](../../chapter-3-sensors-and-perception/lesson-1-types-of-sensors-in-humanoid-robots.md)