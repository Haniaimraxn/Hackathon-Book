"""
DH Parameters and Forward Kinematics for a 2-DOF Planar Manipulator
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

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

def visualize_robot(joint_angles, dh_params):
    """
    Visualize the robot configuration
    """
    robot = DHRobot(dh_params)
    final_transform, all_transforms = robot.forward_kinematics(joint_angles)
    
    # Extract joint positions
    joint_positions = []
    for t in all_transforms:
        joint_positions.append(t[:2, 3])  # Extract x,y coordinates
    
    joint_positions = np.array(joint_positions)
    
    # Plot the robot
    plt.figure(figsize=(10, 6))
    plt.plot(joint_positions[:, 0], joint_positions[:, 1], 'o-', linewidth=3, markersize=8, label='Robot Links')
    plt.scatter(joint_positions[:, 0], joint_positions[:, 1], s=100, zorder=5, label='Joints')
    plt.scatter(joint_positions[-1, 0], joint_positions[-1, 1], s=150, c='red', marker='*', label='End Effector')
    
    plt.grid(True)
    plt.axis('equal')
    plt.title(f'2-DOF Planar Manipulator (θ₁={joint_angles[0]:.2f}, θ₂={joint_angles[1]:.2f})')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.legend()
    plt.show()
    
    return final_transform[:2, 3]  # Return end-effector position

# Example usage
if __name__ == "__main__":
    # Define DH parameters for a 2-DOF planar manipulator
    # (a, alpha, d, theta) - theta will be replaced by joint angles
    dh_params = [
        (5.0, 0.0, 0.0, 0.0),  # Joint 1: a=5, alpha=0, d=0, theta is variable
        (4.0, 0.0, 0.0, 0.0),  # Joint 2: a=4, alpha=0, d=0, theta is variable
    ]
    
    # Calculate forward kinematics for specific joint angles
    joint_angles = [np.pi/4, np.pi/6]  # 45 and 30 degrees
    robot = DHRobot(dh_params)
    final_transform, all_transforms = robot.forward_kinematics(joint_angles)
    
    # Extract end-effector position
    end_effector_pos = final_transform[:2, 3]  # Only x,y coordinates
    print(f"End-effector position: ({end_effector_pos[0]:.2f}, {end_effector_pos[1]:.2f})")
    
    # Visualize the robot
    end_pos = visualize_robot(joint_angles, dh_params)
    print(f"Visualized end-effector position: ({end_pos[0]:.2f}, {end_pos[1]:.2f})")
    
    # Example of calculating multiple positions
    print("\nCalculating workspace for different joint angles:")
    for i in range(0, 5):
        angles = [i * np.pi/8, (i % 2) * np.pi/4]  # Varying joint angles
        pos = robot.forward_kinematics(angles)[0][:2, 3]
        print(f"Angles {angles}: Position ({pos[0]:.2f}, {pos[1]:.2f})")