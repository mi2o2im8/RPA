from openpyxl import Workbook

# Workbook 객체 생성
wb = Workbook()
sheet = wb.active

# 셀에 수식 입력
sheet["A1"] = "=SUM(10,20,30)"        # 10+20+30
sheet["A2"] = "=AVERAGE(10,20,30)"    # 평균

# 범위 연산
sheet["A3"] = 100
sheet["A4"] = 200
sheet["A5"] = 300
sheet["A6"] = "=SUM(A3:A5)"           # 100+200+300

# 저장
wb.save("./01_excel/sample5.xlsx")
wb.close()