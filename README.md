# 5-Axis-Robotic_Arm
I am building a mostly PETG 3D printed desktop 5 axis robotic arm from scratch. It has a reach of 400 mm and should be able to lift around 400 grams of weight at full extension. It folds to a compact 290 x 205 x 295 form factor when not in use. The base and power supply are placed in separate boxes in order to minimize the base footprint. The base has steel plates in it in order to increase the base mass and stabilize it without taking up a lot of space. 

Here is the CAD screenshot of the assembled arm with the power supply box behind it:
![Robot arm with claw](Assets/Fully-Assembled-Arm-with-Power-Supply-Box.png)

I made this robot arm because I wanted a desktop companion that could help with tasks like switching off lights, cleaning off desk items, sorting electrical components, and other helpful chores. However, these goals are not in scope given the amount of time I have for this project, so I am hoping to expand functionality once I have a working base arm. In order to meet this end goal, the robot will need to be able to take voice commands using a microphone, use a camera to navigate the environment and complete the task, talk to me in case it needs to clarify something, and run YOLO, speech to text and text to speech, and maybe a small LLM, all locally. This is why I selected the Nvidia Jetson Orin Nano Super for this project. While it is definitely overkill for the first version, it will definitely be useful in the future for these tasks. Right now I am just going to use V1 to verify that my general arm design and expected lifting capacity are where I want them to be before moving on to add computer vision and autonomous operation.

The software I have created allows you to control the arm directly from your laptop keyboard. Right now I have no way of providing input to the Nvidia Jetson Orin Nano, but once I build the arm and verify my code with the laptop, I will attach a keyboard and change the code to be compatible with the Jetson Orin Nano.

## Goals
- I want this arm to be able to perform precision movements within 1 mm accuracy and repeatability.
- I want the arm to be able to lift at least 400 g. I am not sure if V1 can achieve this because it is a little heavy, so I will have to test it once I build it.
