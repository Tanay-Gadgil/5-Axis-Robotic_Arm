# 5 Axis Robotic Arm
I am building a 5 axis desktop robotic arm from scratch. It will be made mainly out of 3D printed PETG and has a reach of around 400 mm. It should be able to lift around 400 grams of weight at full extension. Also, it folds to a compact 290 x 205 x 295 form factor when not in use. The base and power supply are placed in separate boxes in order to minimize the base footprint. The base has 4.4 kilograms of steel plates in it in order to increase the base mass, stabilizing it without taking up too much space due to the high density of steel. 

Here is the CAD screenshot of the assembled arm with the power supply box behind it:
![Robot arm with claw](Assets/Fully-Assembled-Arm-with-Power-Supply-Box.png)


I made this robot arm because I wanted a desktop companion that could complete tasks like switching off lights, cleaning off desk items, sorting electrical components, and other helpful chores, when given voice commands as input. However, these goals are not in scope given the amount of time I have for this project, so I am hoping to prove my concept of a base arm before expanding functionality. In order to meet the end goal, the robot will need to be able to take voice commands using a microphone, use a camera to navigate the environment and complete the task, talk to me in case it needs to clarify anything, and also run YOLO, speech to text and text to speech, and maybe a small LLM, all locally. This is why I selected the Nvidia Jetson Orin Nano Super for this project. While it is definitely overkill for the first version, it will definitely be useful in the future for these tasks. Right now I am just going to use V1 to verify that my mechanical arm design and expected lifting capacity are where I want them to be before moving on to add computer vision and autonomous operation.

All the CAD files for the parts which I have designed, as well as the fully assembled arm CAD, can be accessed here: [CAD Files](CAD_5_Axis_Robotic_Arm). Additionally, my Onshape document can be viewed using the following link: [5 Axis Robotic Arm Onshape Document](https://cad.onshape.com/documents/b9ce3c37bde2cf60fd15eb24/w/ce9835f75a708b3d995f1f6c/e/292d7b583b5756bb5c6ce51c?renderMode=0&uiState=6b0bbc73a46ccc5fcf52f2f2). To build this arm yourself, you need to purchase all the items in the BOM, 3D print all the individual parts from [CAD Files](CAD_5_Axis_Robotic_Arm), and assemble everything as shown in the CAD. Once I build the arm myself, I will update this repository with more detailed assembly instructions.

The [software](Basic_Arm_Control.py) I have created allows you to control the arm directly from your laptop keyboard. Right now I have no way of providing input to the Nvidia Jetson Orin Nano, but once I build the arm and test my code with the laptop, I will attach a keyboard to and change the code to be compatible with the Jetson Orin Nano.

## Goals for this Iteration
- I want this arm to be able to perform precise movements within 1 mm accuracy and repeatability.
- I want the arm to be able to lift at least 400 g.

## Design Choices
**Four bar arm design:** I decided to use a 4 bar linkage on my arm design in order to minimize extra weight on the arm itself. A motor and pulleys that would otherwise be on the arm are now part of the base rotate joint. This leads to a significant reduction in the arm's total weight (over 25%), increasing the amount of weight that the arm can lift.
**Belts over gears:** Standard gears can have backlash, and high precision planetary gearboxes are expensive. So, I opted to used belts instead, since a properly tensioned belt should have minimal backlash. 
**Torque:** I used an online robot arm torque calculator in order to determine my torque budget and what belt ratios I should use. When I plugged in the lengths of my arm segments and their weights, it told me I needed at most 3.1 N·m of torque on the green link joint to lift 400 g of payload. The STS3250s which I am using for the higher torque joints are rated for 16 kgf·cm (around 1.56 N·m). This means that a 1:2 torque multiplying ratio would fall short after accounting for losses through belt inefficiency (~85%), so I selected a 30:80 torque multiplying ratio instead to account for this. For the pink link, it only needs at most 1.8 N·m of torque, so the STS3215 motors (around 0.98 N·m of torque) with a 30:80 torque multiplying ratio is adequate for that joint. I chose to use servo motors as opposed to steppers because they have built in magnetic encoders, which reduces the number of components needed for precise motion.
**Safety:** I will be using an AC Inlet Switch so that the power supply can quickly be shut off if needed. I will also be keeping all the electronics in a box to reduce the risk of touching any live wires or terminals. I will also be using bootlace ferrules to reduce the chance of stray wires in screw terminals causing shorts. Additionally, I have a fuse to protect against short circuits and overcurrent. And for the exposed wire stubs on the cut servo cables, I will be covering and sealing all of them with electrical tape to make sure they do not touch or short circuit. Here is my full wiring diagram:
![Wiring Diagram](Assets/Arm-Wiring-Schematic.png)
This project does not use a custom PCB.

## Bill of Materials
My [Bill of Materials](BOM_for_5_Axis_Robotic_Arm.csv) shows all the quantities, costs, and purchase links of the parts which are needed to assemble the arm, as well as a brief description of the purpose of each component. The BOM is split into the parts I currently need (USD $443.56 of parts) and parts I already have/have purchased (USD $727.50).

Thanks for reading!
