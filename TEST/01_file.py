from openpyxl import Workbook
wb= Workbook()
sheet=wb.active

sheet.append(['학번','출석','퀴즈1','퀴즈2','중간고사','기말고사','프로젝트','총점','등급'])

students= [
    [1,10,8,5,14,26,12],
    [2,7,3,7,15,24,18],
    [3,9,5,8,8,12,4],
    [4,7,8,7,17,21,18],
    [5,7,8,7,16,25,15],
    [6,3,5,8,8,17,0],
    [7,4,9,10,16,27,18],
    [8,6,6,6,15,19,17],
    [9,10,10,9,19,30,19],
    [10,9,8,8,20,25,20]    
]

for s in students:
    sheet.append(s)

for row in range(2,12):
    sheet[f"D{row}"]= 10

for row in range(2,12):
    sheet[f"H{row}"]= f"=SUM(B{row}:G{row})"

for row in range(2,12):
    attendaned+
    sheet[f"C"]

# if 

wb.save('./Test/scores.xlsx')
wb.close()