#convert mp4 videos to mp3
import os
import subprocess

files = os.listdir("CUC")

for file in files:
    if file.endswith(".mp4") and "Tutorial #" in file:
        tutorial_number = file.split("Tutorial #")[1].replace(".mp4", "")
        name = file.split("|")[0]
        name = name.replace("_", " ").strip()
        print(tutorial_number,name)
        #subprocess.run(["ffmpeg","-i",f"CUC/{file}",f"mp3/{tutorial_number}_{name}.mp3"])
