import logging

# Cấu hình logging
logging.basicConfig(
    filename='arena_tickets.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# Dữ liệu mẫu
ticket_db = [
    {"ticket_id": "T01", "buyer_name": "Nguyen Van A", "price": 500.0, "status": "Booked", "seat": ("A", 1)},
    {"ticket_id": "T02", "buyer_name": "Tran Thi B", "price": 300.0, "status": "Cancelled", "seat": ("B", 5)},
    {"ticket_id": "T03", "buyer_name": "Le Van C", "price": 500.0, "status": "Booked", "seat": ("A", 2)}
]

def find_ticket_by_id(tickets, ticket_id: str):
    """Helper: Tìm vé theo ID"""
    ticket_id = ticket_id.strip().upper()
    for idx, t in enumerate(tickets):
        if t.get("ticket_id") == ticket_id:
            return idx
    return -1

def display_tickets(tickets):
    """Hiển thị danh sách vé"""
    logging.info("User viewed ticket list.")
    if not tickets:
        print("Hiện chưa có vé nào trong hệ thống.")
        return
    
    print("\n--- DANH SÁCH VÉ ---")
    print("Mã Vé | Tên Khách Hàng   | Giá Vé  | Chỗ Ngồi | Trạng Thái")
    print("-" * 60)
    for t in tickets:
        try:
            tid = t.get("ticket_id", "N/A")
            name = t.get("buyer_name", "N/A")
            price = t.get("price", 0.0)
            seat = t.get("seat")
            seat_str = f"{seat[0]}-{seat[1]}" if isinstance(seat, tuple) and len(seat) == 2 else "N/A"
            status = t.get("status", "Unknown")
            if status == "Cancelled":
                status += " [ĐÃ HỦY]"
            print(f"{tid:5} | {name:16} | {price:7.1f} | {seat_str:8} | {status}")
        except Exception as e:
            print("Lỗi: Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại.")
            logging.error(f"Missing key while displaying ticket: {e}")
            return
    print("-" * 60)

def book_ticket(tickets):
    """Đặt vé mới"""
    print("\n--- ĐẶT VÉ MỚI ---")
    ticket_id = input("Nhập mã vé: ").strip().upper()
    
    if find_ticket_by_id(tickets, ticket_id) != -1:
        print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")
        logging.warning(f"Duplicate ticket ID entered: {ticket_id}")
        return tickets
    
    buyer_name = input("Nhập tên khách hàng: ").strip()
    if not buyer_name:
        print("Tên khách hàng không được để trống.")
        return tickets
    
    while True:
        try:
            price = float(input("Nhập giá vé: ").strip())
            if price <= 0:
                print("Giá vé phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Giá vé phải là số. Vui lòng nhập lại.")
            logging.warning("Invalid price input while booking ticket")
    
    area = input("Nhập khu vực ghế: ").strip().upper()
    while True:
        try:
            seat_num = int(input("Nhập số ghế: ").strip())
            if seat_num <= 0:
                print("Số ghế phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")
    
    new_ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (area, seat_num)
    }
    tickets.append(new_ticket)
    print(f"Thành công: Đã đặt vé {ticket_id} cho khách hàng {buyer_name}.")
    logging.info(f"Booked new ticket {ticket_id} for {buyer_name}")
    return tickets

def change_seat(tickets):
    """Đổi chỗ ngồi"""
    print("\n--- ĐỔI CHỖ NGỒI ---")
    ticket_id = input("Nhập mã vé cần đổi chỗ: ").strip().upper()
    idx = find_ticket_by_id(tickets, ticket_id)
    
    if idx == -1:
        print(f"Không tìm thấy vé mang mã {ticket_id}.")
        logging.warning(f"Change seat failed - Ticket {ticket_id} not found")
        return tickets
    
    area = input("Nhập khu vực ghế mới: ").strip().upper()
    while True:
        try:
            seat_num = int(input("Nhập số ghế mới: ").strip())
            if seat_num <= 0:
                print("Số ghế phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")
    
    tickets[idx]["seat"] = (area, seat_num)
    print(f"Thành công: Đã đổi chỗ vé {ticket_id} sang {area}-{seat_num}.")
    logging.info(f"Seat changed for ticket {ticket_id} to {area}-{seat_num}")
    return tickets

def cancel_ticket(tickets):
    """Hủy vé"""
    print("\n--- HỦY VÉ ---")
    ticket_id = input("Nhập mã vé cần hủy: ").strip().upper()
    idx = find_ticket_by_id(tickets, ticket_id)
    
    if idx == -1:
        print(f"Không tìm thấy vé mang mã {ticket_id}.")
        logging.warning(f"Cancel ticket failed - Ticket {ticket_id} not found")
        return tickets
    
    if tickets[idx].get("status") == "Cancelled":
        print(f"Vé {ticket_id} đã ở trạng thái Cancelled trước đó.")
        return tickets
    
    tickets[idx]["status"] = "Cancelled"
    print(f"Thành công: Vé {ticket_id} đã được hủy.")
    logging.warning(f"Ticket {ticket_id} has been cancelled.")
    return tickets

def calculate_total_revenue(tickets):
    """Tính tổng doanh thu chỉ vé Booked (dùng cho Unit Test)"""
    total = 0.0
    for t in tickets:
        try:
            if t.get("status") == "Booked":
                total += float(t.get("price", 0))
        except Exception:
            return 0.0
    return total

def calculate_revenue(tickets):
    """Báo cáo doanh thu"""
    logging.info("Revenue report generated.")
    print("\n--- BÁO CÁO DOANH THU ---")
    if not tickets:
        print("Tổng số vé đã đặt: 0")
        print("Tổng số vé đã hủy: 0")
        print("Tổng doanh thu hợp lệ: 0.0")
        return 0.0
    
    booked = sum(1 for t in tickets if t.get("status") == "Booked")
    cancelled = sum(1 for t in tickets if t.get("status") == "Cancelled")
    revenue = calculate_total_revenue(tickets)
    
    print(f"Tổng số vé đã đặt: {booked}")
    print(f"Tổng số vé đã hủy: {cancelled}")
    print(f"Tổng doanh thu hợp lệ: {revenue:,.1f}")
    return revenue

def main():
    global ticket_db
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===")
        print("1. Xem danh sách vé đã bán")
        print("2. Đặt vé mới")
        print("3. Đổi chỗ ngồi (Cập nhật vé)")
        print("4. Hủy vé")
        print("5. Báo cáo doanh thu")
        print("6. Thoát chương trình")
        print("=" * 50)
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        match choice:
            case "1":
                display_tickets(ticket_db)
            case "2":
                ticket_db = book_ticket(ticket_db)
            case "3":
                ticket_db = change_seat(ticket_db)
            case "4":
                ticket_db = cancel_ticket(ticket_db)
            case "5":
                calculate_revenue(ticket_db)
            case "6":
                logging.info("Ticket management system closed.")
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý vé Rikkei Esports.")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn 1-6.")
                logging.warning("Invalid menu choice selected")

if __name__ == "__main__":
    main()