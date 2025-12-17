// @ts-check

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

/**
 * Creating a sidebar enables you to:
 - create an ordered group of docs
 - render a sidebar for each doc of that group
 - provide next/previous navigation

 The sidebars can be generated from the filesystem, or explicitly defined here.

 Create as many sidebars as you want.

 @type {import('@docusaurus/plugin-content-docs').SidebarsConfig}
 */
const sidebars = {
  // Manual sidebar reflecting the book structure
  tutorialSidebar: [
    'intro',
    {
      type: 'category',
      label: 'Chapter 1: Introduction to Physical AI and Humanoid Robotics',
      items: [
        'chapter-1-introduction-to-physical-ai/lesson-1-defining-physical-ai-theory-and-applications',
        'chapter-1-introduction-to-physical-ai/lesson-2-historical-overview-of-humanoid-robotics',
        'chapter-1-introduction-to-physical-ai/lesson-3-components-of-a-humanoid-robot-hardware-and-software'
      ],
    },
    {
      type: 'category',
      label: 'Chapter 2: Fundamentals of Robot Kinematics',
      items: [
        'chapter-2-fundamentals-of-robot-kinematics/lesson-1-forward-and-inverse-kinematics',
        'chapter-2-fundamentals-of-robot-kinematics/lesson-2-coordinate-systems-and-transformations',
        'chapter-2-fundamentals-of-robot-kinematics/lesson-3-dh-parameters-for-robot-modeling'
      ],
    },
  ],
};

export default sidebars;
