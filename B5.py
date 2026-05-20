confirm = ""
while not (confirm == "n"):
    print("====================================")
    print("KIOSK: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI")
    print("====================================")
    print()
    print()
    print("[Nhập thông tin nhân viên]")
    id = input("1. Nhập ID: ")

    name = input("2. Nhập tên: ")

    while 1:
        salary = float(input("3. Nhập lương (lương > 0): "))
        if salary > 0:
            break
        print("[!] Lương không hợp lệ. Vui lòng nhập lại")

    while 1:
        kpi = float(input("4. Nhập KPI (1.0 đến 5.0): "))
        if kpi > 1 and kpi < 5:
            break 
        print("[!] KPI không hợp lệ. Vui lòng nhập lại")

    while 1:
        year = int(input("5. Nhập số năm kinh nghiệm (Integer >= 0): "))
        if year >= 0:
            break
        print("[!] Số năm không hợp lệ. Vui lòng nhập lại")

    print("====================================")
    print("          E-PROFILE CẬP NHẬT        ")
    print("====================================")
    print(f"""- ID: {id}""" )
    print(f"""- Name: {name}""" )
    print(f"""- Salary: {salary}""" )
    print(f"""- KPI Score: {kpi}""" )
    print(f"""- Experience: {year} year""" )


    print("====================================")
    print("            IT SYSTEM LOG           ")
    print("====================================")
    print(f"""employee_id       | {type(id)}""")
    print(f"""employee_name     | {type(name)}""")
    print(f"""current_salary    | {type(salary)}""")
    print(f"""performance_year  | {type(kpi)}""")
    print(f"""experience_years  | {type(year)}""")

    print("------------------------------------")

    confirm = input("Tiếp tục chương trình? (y/n):")
    if confirm == "n":
        print("Đang tắt Kiosk... Tam biệt!")
