from openpyxl import Workbook
wb= Workbook()
sheet=wb.active

sheet.append(['학번','출석','퀴즈1','퀴즈2','중간고사','기말고사','프로젝트','총점','등급'])

for no in range(1,11):
    sheet.append([no])




wb.save('./Test/scores.xlsx')
wb.close()