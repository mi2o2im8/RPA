#특정 프로그램을 자동 실행하는 방법

#0. 파이썬의 표준 라이브러리
import subprocess

#1. 크롬 브라우저 실행
# chrom_path= 'C:/Program Files/Google/Chrome/Application/.exe' #경로 다시 찾기
# subprocess.Popen(chrom_path)

#크롬 앱이 실행되길 잠시 대기
import time
time.sleep(1)

import pyautogui
pyautogui.hotkey('ctrl','t') #새 탭열기
time.sleep(2)

#2. 메모장 앱 실행 -- 메모장 프로그램 설치 위치.. 알고 싶다면 cmd창에 notepad
# notepad_path= r"" #r붙이면 /일일히 안바꿔도 됨
# subprocess.Popen(notepad_path)

time.sleep(1)
pyautogui.write('Hello.nice to meet you', interval=0.1)

#3. 단축키로 그림판 실행해 보기
pyautogui.hotkey('win','r') #검색 기능
pyautogui.write('mspaint') #그림판 프로그램
pyautogui.press('enter')