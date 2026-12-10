import subprocess
import os

subprocess.run(r'"C:\Program Files\Autodesk\Maya2025\bin\mayapy" C:\Users\freddy.clement\Desktop\turn_generator_maya.py "C:/Users/freddy.clement/Desktop/mon_perso.mb" "C:/Users/freddy.clement/Desktop/temp_turn.mb" "2sec" "mon_perso__turn__"')
subprocess.run(r'"C:\Program Files\Autodesk\Maya2025\bin\Render.exe" -r hw2 -rd C:/Users/freddy.clement/Desktop/turn_render -cam turn_cam1 -fnc "name.#.ext" C:\Users\freddy.clement\Desktop\temp_turn.mb')
os.remove(r'C:/Users/freddy.clement/Desktop/temp_turn.mb')
