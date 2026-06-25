import requests
import os
import json
from datetime import datetime
import time

# Cấu hình API chính
BASE_API = "https://anhcode.io.vn/apiv1/freefire/api.php"

# Màu sắc ANSI
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    PURPLE = '\033[35m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'
    BG_BLACK = '\033[40m'
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'
    BG_PURPLE = '\033[45m'
    BG_CYAN = '\033[46m'
    BG_WHITE = '\033[47m'

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    print(f"""{Colors.BOLD}{Colors.BG_BLACK}
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║         {Colors.YELLOW}🔥🔥🔥  FREE FIRE BOT API - ANHCODE.IO.VN  🔥🔥🔥{Colors.END}{Colors.BOLD}            ║
║                                                                              ║
║              {Colors.CYAN}🎯 4 CHỨC NĂNG{Colors.END}{Colors.BOLD}               ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝{Colors.END}
    """)

def print_menu():
    print(f"""{Colors.BOLD}
╔══════════════════════════════════════════════════════════════════════════════╗
║                        {Colors.YELLOW}📋 CHỌN CHỨC NĂNG{Colors.END}{Colors.BOLD}                              ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║   {Colors.CYAN}[1]{Colors.END} {Colors.GREEN}🚀 JOIN SQUAD{Colors.END}        - Vào phòng và múa emote              ║
║   {Colors.CYAN}[2]{Colors.END} {Colors.PURPLE}📨 SPAM INVITE{Colors.END}       - Spam lời mời vào squad            ║
║   {Colors.CYAN}[3]{Colors.END} {Colors.YELLOW}👥 TEAM 5{Colors.END}            - Tạo team 5 người                   ║
║   {Colors.CYAN}[4]{Colors.END} {Colors.RED}⚡ LAG SQUAD{Colors.END}           - Lag phòng squad                     ║
║   {Colors.CYAN}[5]{Colors.END} {Colors.WHITE}❌ THOÁT{Colors.END}              - Thoát chương trình                 ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝{Colors.END}
    """)

def print_success(message):
    print(f"{Colors.GREEN}✅ {message}{Colors.END}")

def print_error(message):
    print(f"{Colors.RED}❌ {message}{Colors.END}")

def print_info(message):
    print(f"{Colors.CYAN}ℹ️ {message}{Colors.END}")

def print_warning(message):
    print(f"{Colors.YELLOW}⚠️ {message}{Colors.END}")

def print_header(title):
    print(f"\n{Colors.BOLD}{Colors.CYAN}╔{'═' * 50}╗{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}║{Colors.END}  {Colors.YELLOW}{title}{Colors.END}{Colors.BOLD}{Colors.CYAN}  {' ' * (50 - len(title) - 4)}║{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}╚{'═' * 50}╝{Colors.END}\n")

def print_result(data, endpoint, extra_info=None):
    print(f"\n{Colors.BOLD}{Colors.GREEN}╔{'═' * 50}╗{Colors.END}")
    print(f"{Colors.BOLD}{Colors.GREEN}║{Colors.END}  {Colors.YELLOW}✅ KẾT QUẢ THÀNH CÔNG{Colors.END}  {Colors.BOLD}{Colors.GREEN}             ║{Colors.END}")
    print(f"{Colors.BOLD}{Colors.GREEN}╚{'═' * 50}╝{Colors.END}\n")
    
    print(f"{Colors.BOLD}{Colors.CYAN}📌 Endpoint:{Colors.END} {Colors.WHITE}{endpoint}{Colors.END}")
    if extra_info:
        for key, value in extra_info.items():
            print(f"{Colors.BOLD}{Colors.CYAN}🔹 {key}:{Colors.END} {Colors.WHITE}{value}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}⏰ Thời gian:{Colors.END} {Colors.WHITE}{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}{Colors.END}")
    
    print(f"\n{Colors.BOLD}{Colors.YELLOW}📦 Raw Response:{Colors.END}")
    print(f"{Colors.WHITE}{json.dumps(data, indent=2, ensure_ascii=False)}{Colors.END}")

def join_squad():
    clear_screen()
    print_banner()
    print_header("🚀 JOIN SQUAD - Vào phòng và múa")
    
    print(f"{Colors.BOLD}{Colors.CYAN}🔢 Nhập teamcode (7 số):{Colors.END} ", end="")
    tc = input().strip()
    
    if not tc.isdigit() or len(tc) != 7:
        print_error("Teamcode phải là 7 chữ số!")
        input(f"\n{Colors.YELLOW}Nhấn Enter để quay lại...{Colors.END}")
        return
    
    print(f"{Colors.BOLD}{Colors.CYAN}👤 Nhập UIDs (cách nhau bằng dấu phẩy, ví dụ: 111,222,333):{Colors.END} ", end="")
    uids = input().strip()
    
    print_info("Đang gửi yêu cầu join squad...")
    
    url = f"{BASE_API}/join"
    try:
        response = requests.get(url, params={'tc': tc, 'uids': uids}, timeout=30)
        data = response.json()
        
        extra = {
            'Teamcode': tc,
            'UIDs': uids if uids else 'Không có'
        }
        print_result(data, 'join', extra)
        
    except Exception as e:
        print_error(f"Lỗi: {str(e)}")
    
    input(f"\n{Colors.YELLOW}Nhấn Enter để quay lại menu...{Colors.END}")

def spam_invite():
    clear_screen()
    print_banner()
    print_header("📨 SPAM INVITE - Spam lời mời vào squad")
    
    print(f"{Colors.BOLD}{Colors.CYAN}🎯 Nhập UID mục tiêu (8-11 số):{Colors.END} ", end="")
    uid = input().strip()
    
    if not uid.isdigit() or len(uid) < 8 or len(uid) > 11:
        print_error("UID phải từ 8-11 chữ số!")
        input(f"\n{Colors.YELLOW}Nhấn Enter để quay lại...{Colors.END}")
        return
    
    print_info("Đang gửi yêu cầu spam lời mời...")
    
    url = f"{BASE_API}/sinv"
    try:
        response = requests.get(url, params={'uid': uid}, timeout=30)
        data = response.json()
        
        extra = {
            'UID mục tiêu': uid
        }
        print_result(data, 'sinv', extra)
        
    except Exception as e:
        print_error(f"Lỗi: {str(e)}")
    
    input(f"\n{Colors.YELLOW}Nhấn Enter để quay lại menu...{Colors.END}")

def team5():
    clear_screen()
    print_banner()
    print_header("👥 TEAM 5 - Tạo team 5 người")
    
    print(f"{Colors.BOLD}{Colors.CYAN}👤 Nhập UID người được mời (8-11 số):{Colors.END} ", end="")
    uid = input().strip()
    
    if not uid.isdigit() or len(uid) < 8 or len(uid) > 11:
        print_error("UID phải từ 8-11 chữ số!")
        input(f"\n{Colors.YELLOW}Nhấn Enter để quay lại...{Colors.END}")
        return
    
    print_info("Đang tạo team 5...")
    
    url = f"{BASE_API}/team5"
    try:
        response = requests.get(url, params={'uid': uid}, timeout=30)
        data = response.json()
        
        extra = {
            'UID': uid,
            'Team size': '5'
        }
        print_result(data, 'team5', extra)
        
    except Exception as e:
        print_error(f"Lỗi: {str(e)}")
    
    input(f"\n{Colors.YELLOW}Nhấn Enter để quay lại menu...{Colors.END}")

def lag_squad():
    clear_screen()
    print_banner()
    print_header("⚡ LAG SQUAD - Lag phòng squad")
    
    print(f"{Colors.BOLD}{Colors.CYAN}🔢 Nhập teamcode (7 số):{Colors.END} ", end="")
    tc = input().strip()
    
    if not tc.isdigit() or len(tc) != 7:
        print_error("Teamcode phải là 7 chữ số!")
        input(f"\n{Colors.YELLOW}Nhấn Enter để quay lại...{Colors.END}")
        return
    
    print_info("Đang lag phòng...")
    
    url = f"{BASE_API}/lag"
    try:
        response = requests.get(url, params={'tc': tc}, timeout=30)
        data = response.json()
        
        extra = {
            'Teamcode': tc
        }
        print_result(data, 'lag', extra)
        
    except Exception as e:
        print_error(f"Lỗi: {str(e)}")
    
    input(f"\n{Colors.YELLOW}Nhấn Enter để quay lại menu...{Colors.END}")

def main():
    while True:
        clear_screen()
        print_banner()
        print_menu()
        
        print(f"{Colors.BOLD}{Colors.YELLOW}👉 Nhập lựa chọn (1-5):{Colors.END} ", end="")
        choice = input().strip()
        
        if choice == '1':
            join_squad()
        elif choice == '2':
            spam_invite()
        elif choice == '3':
            team5()
        elif choice == '4':
            lag_squad()
        elif choice == '5':
            clear_screen()
            print(f"""
{Colors.BOLD}{Colors.GREEN}
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║           {Colors.YELLOW}👋 CẢM ƠN BẠN ĐÃ SỬ DỤNG!{Colors.GREEN}              ║
║                                                              ║
║              {Colors.CYAN}🔥 HẸN GẶP LẠI!{Colors.GREEN}                        ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝{Colors.END}
            """)
            break
        else:
            print_error("Lựa chọn không hợp lệ! Vui lòng nhập 1-5")
            input(f"\n{Colors.YELLOW}Nhấn Enter để thử lại...{Colors.END}")

if __name__ == '__main__':
    try:
        import json
    except ImportError:
        pass
    main()
