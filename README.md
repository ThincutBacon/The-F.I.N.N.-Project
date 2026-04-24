# The F.I.N.N. Project
___

Here is a record of my process in trying to build a personalized 
local AI companion system using a pre-trained language model.


## About F.I.N.N.
___

Finn AKA Friendly Interactive Neural Network is the name I have
given to this project, the first step in creating this digital
companion.

## Credits
___
This project has been created using the model Phi provided by
the open-source tool Ollama (https://ollama.com/).

Otherwise, all code has been written by me, Kanon Nishiyama.

## Before Running
___
When trying to run this program, make sure to have the following set up:
1. Install Ollama (https://ollama.com/) and ready the Phi model
2. Install all modules by using ` pip install -r .\requirements.txt`

## Files
___
### Directory Structure
- classes
  - Chat.py
- memory
  - memory.json
- modules
  - file_handling.py
  - input_handling.py
  - output_handling.py
- driver.py
- README.md
- requirements.txt

### classes
A folder that contains class files.

### Chat.py
Contains the Chat class

### memory
A folder that contains json files accessible by the AI.

### memory.json   
Stores context for the AI to base their answers on.

### modules
A folder that contains modules separated by purpose.

### file_handling.py    
Contains functions for handling files.

### input_handling.py    
Contains functions for handling input.

### output_handling.py    
Contains functions for handling output.

### driver.py
Where code is ran and tested.

### requirements.txt
Contains all required resources used by the program.
