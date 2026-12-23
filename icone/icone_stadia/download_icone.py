import sys
import os
import os.path

dirhome=os.getcwd()
dir_icone_stadia=dirhome+'/icone_stadia/'
filename='file_ID.dat'

for i in range(1,61):
    print ('Downloading file ', i)
    os.chdir(dir_icone_stadia)
    cmd_download='wget https://www.gstatic.com/stadia/gamers/avatars/xxhdpi/avatar_'+str(i).rjust(2, '0')+'.png'
    os.system(cmd_download)


#https://www.gstatic.com/stadia/gamers/avatars/xxhdpi/avatar_01.png
