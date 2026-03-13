# =========================================================================
# HÀM 1: Thuật toán Tham lam (Greedy) đếm số phân vùng cần thiết
# =========================================================================
def count_partitions(arr, max_limit):
    count = 1
    current_sum = 0
    
    for x in arr:
        # Nếu cộng thêm phần tử này mà vượt giới hạn -> tạo phân vùng mới
        if current_sum + x > max_limit:
            count += 1
            current_sum = x
        else:
            current_sum += x
            
    return count

# =========================================================================
# HÀM 2: In mảng kết quả với vạch ngăn cách
# =========================================================================
def print_optimal_partition(arr, max_sum):
    current_sum = 0
    print("\n[ KẾT QUẢ PHÂN VÙNG ]: [ ", end="")
    
    for x in arr:
        if current_sum + x > max_sum:
            print("] | [ ", end="")
            current_sum = 0
        print(f"{x} ", end="")
        current_sum += x
        
    print("]\n")

# =========================================================================
# HÀM 3: Tìm kiếm nhị phân và in bảng mô phỏng (Trace Table)
# =========================================================================
def binary_search_optimal_sum(arr, k):
    low = max(arr)  # Không gian nghiệm nhỏ nhất
    high = sum(arr) # Không gian nghiệm lớn nhất
    optimal_result = high
    
    print("\n" + "="*75)
    print("                 BẢNG THÔNG TIN MÔ PHỎNG (TRACE TABLE)")
    print("="*75)
    print(f"{'Low':<10} | {'High':<10} | {'Mid':<10} | {'Số phân vùng':<15} | {'Trạng thái'}")
    print("-" * 75)
    
    while low <= high:
        mid = (low + high) // 2
        parts_needed = count_partitions(arr, mid)
        
        status = ""
        if parts_needed <= k:
            status = "KHẢ THI (Giảm High)"
            optimal_result = mid
            high = mid - 1
        else:
            status = "QUÁ NHỎ (Tăng Low)"
            low = mid + 1
            
        # In ra từng bước chạy của thuật toán
        print(f"{low:<10} | {high:<10} | {mid:<10} | {parts_needed:<15} | {status}")
        
    print("="*75)
    return optimal_result

# =========================================================================
# HÀM CHÍNH (Chạy tuần tự)
# =========================================================================
def main():
    print("=== CHƯƠNG TRÌNH MÔ PHỎNG BÀI TOÁN PHÂN VÙNG MẢNG TỐI ƯU ===\n")
    
    try:
        # 1. Nhập dữ liệu
        n = int(input("Nhập số lượng phần tử của mảng (N): "))
        arr = []
        print("Nhập lần lượt các phần tử:")
        for i in range(n):
            val = int(input(f"  a[{i}] = "))
            arr.append(val)
            
        k = int(input("\nNhập số lượng phân vùng cần chia (K): "))
        
        # Kiểm tra điều kiện đầu vào
        if k <= 0 or k > n:
            print(f"\n[Lỗi] K phải lớn hơn 0 và nhỏ hơn hoặc bằng N ({n}).")
            return
            
        # 2. Chạy thuật toán và in bảng mô phỏng
        optimal_sum = binary_search_optimal_sum(arr, k)
        
        # 3. In kết quả cuối cùng
        print(f"\n=> KẾT LUẬN: Tổng lớn nhất tối thiểu tìm được là: {optimal_sum}")
        print_optimal_partition(arr, optimal_sum)
        
    except ValueError:
        print("\n[Lỗi] Vui lòng chỉ nhập số nguyên!")

# Khởi chạy chương trình
if __name__ == "__main__":
    main()