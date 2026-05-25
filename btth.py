import datetime
current_year = datetime.date.today().year

member_data = "   nGuyen vaN aN  ;  2004   "

while True:
    print('---------- MENU ----------')
    print('1. Hiển thị chuỗi dữ liệu gốc ')
    print('2. Chuẩn hóa Họ tên và tính Tuổi')
    print('3. Tạo Mã ID và Email tự động')
    print('4. Thoát chương trình')
    print('=' * 33)

    choice = input('Nhập lựa chọn của bạn (1-4): ')

    # chức năng 1
    if choice == '1':
        print(f'Chuỗi dữ liệu gốc hiện tại:\n{member_data}')

    # chức năng 2
    elif choice == '2':

        data_parts = member_data.split(';')
        full_name = data_parts[0].strip().title()
        birth_year = int(data_parts[1].strip())

        age = current_year - birth_year

        print('[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]: ')
        print('- Họ và tên:', full_name)
        print(f'- Tuổi hiện tại: {age} tuổi')

    # chức năng 3
    elif choice == '3':

        data_parts = member_data.split(';')
        full_name = data_parts[0].strip().title()
        birth_year = data_parts[1].strip()
        name_parts = full_name.split()

        first_name = name_parts[0]
        middle_name = name_parts[1]
        last_name = name_parts[2]

        member_id = last_name.upper() + birth_year[-2:]

        email = (
            f'{first_name[0]}'
            f'{middle_name[0]}'
            f'{last_name}@company.com'
        ).lower()

        print('=' * 33)
        print('   THẺ THÀNH VIÊN MỚI   ')
        print('=' * 33)
        print('Họ và tên:', full_name)
        print('Mã id:', member_id)
        print('Email:', email)

    # chức năng 4
    elif choice == '4':
        print("Chương trình đã dừng!")
        break

    else:
        print('Lựa chọn không hợp lệ, vui lòng chọn lại!')