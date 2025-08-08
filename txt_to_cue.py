import sys
import os
from datetime import datetime, timedelta

# Python script to make cue based on txt file. If you want to change time and track delimeter, 
# set txt_delimeter and track_delimeter appropriately. 
# To use this script, simply type python main.py in the same directory with mix,
# or provide path as the argument to script, like this python main.py "~/Music/Mix Folder"
# And of course, you can change audio extensions
# Current format is [time performer - title] (without square brackets)

# Personally, I use this script for rekt.network mixes, and f1rstpers0n mixes
# Also, !BE CAREFUL!, when using this script

audio_extensions = [
	".flac", ".mp3", ".wav"
]

cue_header_template = (
	'PERFORMER "Various Artists"\n' +
	'TITLE "{title}"\n' +
	'FILE "{audiofile}" {audiotype}\n'
)
cue_track_number = '  TRACK {number} AUDIO'
cue_performer = '    PERFORMER "{performer}"'
cue_title = '    TITLE "{title}"'
cue_index = '    INDEX 01 {index}'

txt_delimeter = " "
track_delimeter = " - "

def convert_time(time_str):
	time_obj = datetime.strptime(time_str, "%H:%M:%S").time()
	delta = timedelta(
		hours=time_obj.hour,
		minutes=time_obj.minute,
		seconds=time_obj.second
	)
	total_seconds = delta.total_seconds()
	minutes = int(total_seconds // 60)
	seconds = int(total_seconds % 60)
	return '{minutes}:{seconds}'.format(
		minutes=str(minutes).zfill(2), seconds=str(seconds).zfill(2)
	)

path = os.getcwd()

if len(sys.argv) > 1:
	path = sys.argv[1]
	os.chdir(path)

target_txt = ''
target_audio = None

for file in os.listdir("./"):
	filename, extension = os.path.splitext(file)
	if extension == ".txt":
		target_txt = file
	elif extension in audio_extensions:
		target_audio = [filename, extension]

loop_number = 1

with open(target_audio[0] + '.cue', 'a') as cue_sheet:
	cue_sheet.write(
		cue_header_template.format(
			title=target_audio[0],
			audiofile=target_audio[0] + target_audio[1],
			audiotype=target_audio[1][1:].upper()
		)
	)
	with open(target_txt, 'r') as txt_file:
		for line in txt_file:
			time, track = line.split(txt_delimeter, 1)
			performer, track_title = track.split(track_delimeter, 1)
			if len(time.split(':')) < 3:
				time = "00:" + time
			track_number = cue_track_number.format(
				number=str(loop_number).zfill(2)
			)
			performer = cue_performer.format(performer=performer)
			title = cue_title.format(title=track_title.replace("\n", ''))
			index = cue_index.format(index=convert_time(time) + ":00")
			cue_track = (
				track_number + "\n" + performer + "\n" + title + "\n" + index + "\n"
			)
			loop_number += 1
			cue_sheet.write(cue_track)
