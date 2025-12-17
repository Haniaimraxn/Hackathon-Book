---
title: Coordinate Systems and Transformations
sidebar_position: 2
description: Understanding how robots represent and transform positions and orientations in space
---

# Coordinate Systems and Transformations

## Learning Objectives

By the end of this lesson, you will be able to:
- Explain different coordinate systems used in robotics
- Perform transformations between coordinate systems
- Understand rotation matrices and their properties
- Apply homogeneous transformation matrices to robotic problems
- Calculate compound transformations

## Introduction

Coordinate systems are fundamental to robotics as they provide a framework for representing positions and orientations in space. For humanoid robots to interact effectively with their environment, they must be able to transform positions between different coordinate systems, such as the robot's base frame, individual joint frames, and the global world frame.

## Types of Coordinate Systems

### World Coordinate System (Global Frame)

The world coordinate system is a fixed reference frame that typically remains constant across the robot's operational environment. It serves as the common reference for all other coordinate systems.

### Base Coordinate System

The base coordinate system is fixed relative to the robot's base. For humanoid robots, this is often located at the robot's center of mass or at the base of the torso.

### Joint Coordinate Systems

Each joint has its own coordinate system that moves with the joint. These coordinate systems are defined relative to the previous joint in the kinematic chain.

### End-Effector Coordinate System

The end-effector coordinate system is attached to the robot's end-effector (e.g., hand or foot) and is used to specify the desired position and orientation.

## Representing Orientation

### Rotation Matrices

A rotation matrix is a 3x3 matrix that describes the orientation of one coordinate system relative to another. For a 3D rotation, it consists of three orthonormal vectors representing the directions of the new axes in the original coordinate system.

For example, a rotation around the Z-axis by angle θ:

```
Rz(θ) = [cos(θ)  -sin(θ)   0]
        [sin(θ)   cos(θ)   0]
        [  0        0      1]
```

### Euler Angles

Euler angles represent orientation using three angles that correspond to sequential rotations around different axes. Common conventions include ZYX, XYZ, and ZYZ.

### Quaternions

Quaternions provide a compact, non-singular representation of rotation that avoids the gimbal lock problem associated with Euler angles. A quaternion is represented by four values [w, x, y, z], where w is the scalar part and [x, y, z] is the vector part.

## Homogeneous Transformations

Homogeneous transformation matrices combine rotation and translation into a single 4x4 matrix, making it possible to represent both position and orientation transformations simultaneously:

```
T = [R  P]
    [0  1]
```

Where:
- R is a 3x3 rotation matrix
- P is a 3x1 translation vector
- 0 is a 1x3 zero vector
- 1 is the scalar 1

### Transformation Composition

Transformations can be composed by multiplying the matrices. If T₁ is the transformation from frame A to B, and T₂ is the transformation from frame B to C, then the transformation from A to C is given by T₁ * T₂.

## Transformation Examples

### Point Transformation

To transform a point from one coordinate system to another:
```
P_target = T * P_source
```

Where P_source is the point in the source coordinate system (with an added 1 as the fourth component), T is the homogeneous transformation matrix, and P_target is the point in the target coordinate system.

### Frame Transformation

To transform a frame by a rotation and translation, create the appropriate transformation matrix and apply it to the frame's points.

## Applications in Humanoid Robots

### Multi-Link Systems

Humanoid robots have multiple limbs, each with their own coordinate systems. Transformations allow the robot to determine the position of any point relative to any reference frame.

### Sensor Data Integration

Sensors like cameras and IMUs provide data in their own coordinate systems. Transformations are needed to convert this data to the robot's base frame for decision making.

### Motion Planning

When planning movements, transformations help determine how to move from one configuration to another while respecting constraints.

### Human-Robot Interaction

For effective interaction with humans, the robot must transform human actions from the human's frame of reference to its own frame of reference.

## Hands-on Exercise

In this exercise, you will implement coordinate transformations and visualize them:

1. Create a Python script that performs coordinate transformations
2. Visualize the transformation of points between different coordinate systems
3. Implement a function that calculates compound transformations

Sample Python code structure:

```python
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def rotation_matrix_z(theta):
    """Create a rotation matrix around the Z-axis"""
    return np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta),  np.cos(theta), 0],
        [0,              0,             1]
    ])

def homogeneous_transform(rotation, translation):
    """Create a homogeneous transformation matrix"""
    transform = np.eye(4)
    transform[0:3, 0:3] = rotation
    transform[0:3, 3] = translation
    return transform

def transform_point(point, transform_matrix):
    """Transform a 3D point using a 4x4 transformation matrix"""
    # Add homogeneous coordinate
    point_h = np.append(point, 1)
    transformed_h = transform_matrix @ point_h
    # Remove homogeneous coordinate
    return transformed_h[:3]

# Example: Transform a point
rotation = rotation_matrix_z(np.pi/4)  # 45-degree rotation
translation = np.array([2, 1, 0])      # Translation by (2, 1, 0)
T = homogeneous_transform(rotation, translation)

# Transform a point from local to global coordinates
local_point = np.array([1, 0, 0])
global_point = transform_point(local_point, T)

print(f"Local point: {local_point}")
print(f"Global point: {global_point}")

# Visualization
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Plot original point
ax.scatter(0, 0, 0, color='red', s=100, label='Origin')
ax.scatter(*local_point, color='blue', s=100, label='Local Point')
ax.scatter(*global_point, color='green', s=100, label='Transformed Point')

ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.legend()
ax.set_title('Coordinate Transformation Visualization')
plt.show()
```

## Summary

Coordinate systems and transformations are essential tools for representing and manipulating spatial relationships in robotics. Understanding how to represent orientations using rotation matrices, Euler angles, or quaternions, and how to compose transformations using homogeneous transformation matrices, is crucial for developing humanoid robots capable of complex movements and interactions.

## Key Terms
- World Coordinate System: Fixed global reference frame
- Base Coordinate System: Coordinate system fixed relative to robot's base
- Rotation Matrix: 3x3 matrix describing orientation between coordinate systems
- Euler Angles: Three angles representing orientation through sequential rotations
- Quaternions: Compact representation of rotation using 4 parameters
- Homogeneous Transformation: 4x4 matrix combining rotation and translation
- Gimbal Lock: Loss of one degree of freedom in Euler angle representation

## Navigation
[Previous Lesson: Forward and Inverse Kinematics](../lesson-1-forward-and-inverse-kinematics.md) | [Next Lesson: DH Parameters for Robot Modeling](../lesson-3-dh-parameters-for-robot-modeling.md)