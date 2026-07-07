from openpyxl import load_workbook

# 병합된 셀이 있는 파일 열기
wb = load_workbook("./01_excel/sample6.xlsx")
sheet = wb.active

# B2:D2 병합 해제
sheet.unmerge_cells("B2:D2")

# 저장
wb.save("./01_excel/sample6_unmerge.xlsx")
wb.close()