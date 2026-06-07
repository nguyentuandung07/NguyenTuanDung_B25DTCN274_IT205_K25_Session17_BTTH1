# Khởi tạo biến toàn cục
raw_logs = []
processed_logs = []

def clean_and_load_logs(raw_input_string):
    """
    Làm sạch chuỗi log thô bằng maketrans và translate, sau đó tách thành danh sách.
    Loại bỏ các ký tự rác: !, @, #, $
    """
    global raw_logs
    
    # Bảng ánh xạ: Xóa các ký tự rác
    garbage_chars = "!@#$"
    translation_table = str.maketrans("", "", garbage_chars)
    
    # Làm sạch chuỗi và tách theo dấu ';'
    cleaned_string = raw_input_string.translate(translation_table)
    split_logs = cleaned_string.split(';')
    
    # Loại bỏ khoảng trắng thừa ở hai đầu mỗi log và lưu vào raw_logs
    raw_logs = [log.strip() for log in split_logs if log.strip()]
    return len(raw_logs)

def filter_warning_logs():
    """
    Lọc các log cảnh báo nguy hiểm (ERROR, CRITICAL) sử dụng List Comprehension.
    """
    global raw_logs, processed_logs
    
    # Bẫy 1: Kiểm tra dữ liệu rỗng
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return False
        
    # Yêu cầu bắt buộc: Dùng List Comprehension
    processed_logs = [
        log for log in raw_logs 
        if "error" in log.lower() or "critical" in log.lower()
    ]
    return True

def mask_ip_addresses(logs_to_mask):
    """
    Duyệt qua danh sách log, tìm và che giấu 2 dải số cuối của IP (VD: 192.168.*.*)
    """
    masked_result = []
    
    for log in logs_to_mask:
        words = log.split()
        masked_words = []
        
        for word in words:
            # Nhận diện địa chỉ IP cơ bản (chứa 3 dấu chấm)
            if word.count('.') == 3:
                parts = word.split('.')
                # Mã hóa 2 dải số cuối
                parts[2] = '*'
                parts[3] = '*'
                masked_ip = '.'.join(parts)
                masked_words.append(masked_ip)
            else:
                masked_words.append(word)
                
        # Nối lại thành dòng log hoàn chỉnh (Bẫy 2: Log không có IP vẫn được giữ nguyên)
        masked_result.append(" ".join(masked_words))
        
    return masked_result

def start_system():
    """
    Giao diện dòng lệnh chính của chương trình.
    """
    global raw_logs, processed_logs
    
    while True:
        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-4): ")
        
        if choice == '1':
            print("\n--- NẠP DỮ LIỆU LOG ---")
            raw_data = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
            count = clean_and_load_logs(raw_data)
            print(f"Đã làm sạch và lưu {count} dòng log vào hệ thống.")
            
        elif choice == '2':
            print("\n--- LỌC CẢNH BÁO ---")
            if filter_warning_logs():
                if processed_logs:
                    print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
                    for log in processed_logs:
                        print(f"- {log}")
                else:
                    print("Hệ thống an toàn, không có cảnh báo nguy hiểm.")
                    
        elif choice == '3':
            print("\n--- MÃ HÓA IP ---")
            # Bẫy 1: Kiểm tra dữ liệu rỗng tại chức năng 3
            if not raw_logs:
                print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
            elif not processed_logs:
                print("Không có log nguy hiểm nào để xuất báo cáo (hoặc bạn chưa chạy chức năng 2).")
            else:
                masked_logs = mask_ip_addresses(processed_logs)
                print("Báo cáo log an toàn:")
                for index, log in enumerate(masked_logs, 1):
                    print(f"{index}. {log}")
                    
        elif choice == '4':
            print("\nĐóng hệ thống. Tạm biệt!")
            break
            
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 4.")

# Kích hoạt chương trình
if __name__ == "__main__":
    start_system()