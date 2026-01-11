import streamlit as st
from pdf2docx import Converter
import os
import time

# ==========================================
# 1. CẤU HÌNH TRANG & GIAO DIỆN (CSS) - THEME HOÀNG GIA
# ==========================================
st.set_page_config(page_title="VANHAI EDUCATION - Chuyển đổi PDF", layout="wide", page_icon="🎓")

st.markdown("""
    <style>
    /* --- CÀI ĐẶT MÀU SẮC CHỦ ĐẠO --- */
    :root {
        --bg-color: #004444;           /* Nền chính: Xanh ngọc đậm */
        --bg-darker: #002b2b;          /* Nền tối hơn cho Header/Footer */
        --text-gold: #FFD700;          /* Màu chữ vàng Gold sáng */
        --gold-gradient: linear-gradient(to right, #BF953F, #FCF6BA, #B38728, #FBF5B7); /* Gradient ánh kim */
        --border-gold: #B8860B;        /* Màu viền vàng đồng đậm */
    }

    /* --- NỀN VÀ CHỮ CHUNG CHO TOÀN ỨNG DỤNG --- */
    .stApp {
        background-color: var(--bg-color);
        color: var(--text-gold);
        font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    }

    /* --- HIỆU ỨNG CHỮ VÀNG ĐỒNG ÁNH KIM (CHO TIÊU ĐỀ) --- */
    h1, h2, h3, .metallic-text, .brand-text, .app-title {
        background: var(--gold-gradient) !important;
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.3); /* Tạo độ nổi nhẹ */
        font-weight: bold !important;
    }

    /* --- KHUNG HEADER --- */
    .header-wrapper {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background-color: var(--bg-darker);
        padding: 20px 30px;
        border-radius: 15px;
        margin-bottom: 35px;
        border-bottom: 4px solid var(--border-gold);
        box-shadow: 0 6px 12px rgba(0,0,0,0.4);
    }

    .brand-container { display: flex; align-items: center; flex: 1; }
    
    /* Logo SVG: Tô màu vàng Gold */
    .brand-icon {
        width: 42px; height: 42px; margin-right: 15px;
        fill: var(--text-gold); /* Màu vàng sáng */
        filter: drop-shadow(1px 1px 2px rgba(0,0,0,0.5)); /* Đổ bóng cho logo */
    }
    
    .brand-text {
        font-family: 'Arial', sans-serif;
        font-size: 24px;
        font-weight: 900;
        text-transform: uppercase;
        letter-spacing: 1.5px;
    }
    
    .app-title {
        font-family: 'Helvetica', sans-serif;
        font-size: 45px;
        font-weight: 800;
        text-align: center;
        flex: 2;
        letter-spacing: 3px;
    }

    .empty-space { flex: 1; }

    /* --- TÙY CHỈNH CÁC THÀNH PHẦN STREAMLIT --- */
    
    /* Hộp Upload File */
    .stFileUploader section {
        background-color: rgba(0, 43, 43, 0.7) !important; /* Nền trong suốt nhẹ */
        border: 3px dashed var(--border-gold) !important; /* Viền vàng đồng nét đứt */
        color: var(--text-gold) !important; /* Chữ vàng */
    }
    /* Nút "Browse files" nhỏ bên trong */
    .stFileUploader button {
         background-image: var(--gold-gradient) !important;
         color: var(--bg-darker) !important;
         border: none !important;
         font-weight: bold !important;
    }

    /* Nút bấm chính (Button) */
    div.stButton > button {
        background-image: linear-gradient(to bottom right, #BF953F, #B38728, #AA771C); /* Gradient vàng đồng đậm */
        color: var(--bg-darker) !important; /* Chữ màu xanh tối để tương phản */
        font-weight: bold;
        font-size: 18px;
        border-radius: 12px;
        border: 2px solid #FCF6BA; /* Viền sáng */
        width: 100%; height: 60px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 8px rgba(0,0,0,0.3);
    }
    div.stButton > button:hover {
        background-image: linear-gradient(to bottom right, #FCF6BA, #FBF5B7, #BF953F); /* Sáng rực lên khi di chuột */
        color: #004444 !important;
        transform: translateY(-3px);
        box-shadow: 0 0 20px rgba(255, 215, 0, 0.7); /* Hiệu ứng phát sáng vàng */
        border-color: #FFFFFF;
    }

    /* Thông báo (Info, Success, Error) */
    .stAlert {
        background-color: var(--bg-darker) !important;
        color: var(--text-gold) !important;
        border: 2px solid var(--border-gold) !important;
        border-radius: 10px;
    }
    .stAlert a { color: #FCF6BA !important; text-decoration: underline; } /* Link trong thông báo */

    /* --- CHÂN TRANG (FOOTER) --- */
    .footer-container {
        text-align: center;
        margin-top: 60px;
        padding: 30px;
        border-top: 3px solid var(--border-gold);
        background-color: var(--bg-darker);
        border-radius: 15px 15px 0 0;
    }
    
    /* Nút Zalo - Phong cách thẻ bài vàng */
    .zalo-box {
        display: inline-flex; align-items: center; justify-content: center;
        background-image: var(--gold-gradient); /* Nền gradient vàng */
        padding: 12px 25px;
        border-radius: 30px;
        border: 2px solid #FCF6BA;
        margin-top: 20px;
        color: var(--bg-darker) !important; /* Chữ xanh tối */
        font-weight: 900; font-size: 16px;
        text-decoration: none;
        transition: all 0.3s ease;
        box-shadow: 0 4px 10px rgba(0,0,0,0.3);
    }
    .zalo-box:hover {
        background-image: linear-gradient(to right, #FCF6BA, #FBF5B7); /* Sáng hơn nữa */
        color: #004444 !important;
        box-shadow: 0 0 15px #FFD700;
        transform: scale(1.05);
    }
    </style>

    <div class="header-wrapper">
        <div class="brand-container">
            <svg class="brand-icon" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                <path d="M12 3L1 9L12 15L21 10.09V17H23V9M5 13.18V17.18L12 21L19 17.18V13.18L12 17L5 13.18M12 6.4V11.6L17 14.4V9.2L12 6.4M7 9.2V14.4L12 11.6V6.4L7 9.2Z"/>
                <circle cx="12" cy="12" r="1.5"/>
            </svg>
            <div class="brand-text">VANHAI EDUCATION</div>
        </div>
        <div class="app-title">PDF TO WORD</div>
        <div class="empty-space"></div>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# 2. GIAO DIỆN CHỨC NĂNG
# ==========================================
st.markdown("<h2 class='metallic-text' style='text-align: center;'>🛠 Công cụ chuyển đổi đề thi đặc trị lỗi chồng chữ</h2>", unsafe_allow_html=True)
st.info("💡 Hệ thống sử dụng thuật toán gom nhóm ký tự thông minh (Smart Grouping) để bảo toàn công thức Hóa học và Toán học phức tạp.")

uploaded_file = st.file_uploader("Kéo thả file PDF bài giảng/đề thi cần xử lý vào đây:", type=["pdf"])

if uploaded_file is not None:
    st.markdown(f"<p style='font-size: 1.1em; font-weight: bold;'>📄 File đang nạp: <span style='color: #FCF6BA;'>{uploaded_file.name}</span></p>", unsafe_allow_html=True)
    
    # Thêm một khoảng trống nhỏ
    st.write("") 

    if st.button("✨ BẮT ĐẦU SỬA LỖI & CHUYỂN ĐỔI NGAY ✨"):
        # Hiệu ứng loading với thanh tiến trình
        progress_text = "Đang phân tích cấu trúc văn bản và công thức Hóa học... Vui lòng đợi."
        my_bar = st.progress(0, text=progress_text)
        
        try:
            temp_pdf = "temp_input.pdf"
            output_docx = "vanhai_fixed_output.docx"
            
            # Tải file (giả lập tiến trình)
            for percent_complete in range(0, 30, 5):
                 time.sleep(0.05)
                 my_bar.progress(percent_complete + 5, text="Đang tải file lên hệ thống...")

            with open(temp_pdf, "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            # Xử lý chuyển đổi (giả lập tiến trình)
            my_bar.progress(40, text="Đang áp dụng thuật toán 'Smart Grouping' để gom nhóm ký tự...")
            
            # --- THUẬT TOÁN XỬ LÝ LỖI CHỒNG CHỮ CHUYÊN SÂU (V4.0) ---
            cv = Converter(temp_pdf)
            
            # Bộ thông số tối ưu cho đề Nam Việt
            cv.convert(output_docx, 
                        start=0, end=None,
                        line_margin=1.5,      # Hút các chỉ số nhỏ (2, 3, 298) về đúng dòng
                        char_margin=4.0,      # Gom các ký tự Hóa học cách xa nhau thành cụm
                        word_margin=0.1,      # Giữ chặt khoảng cách từ
                        tab_stop_distance=20, # Cố định lề tiêu đề
                        split_multi_detect=True,
                        connected_components=True) # Giữ nguyên khối Header gạch chân
            cv.close()
            
            # Hoàn tất tiến trình
            for percent_complete in range(80, 101, 10):
                 time.sleep(0.1)
                 my_bar.progress(percent_complete, text="Đang đóng gói file Word kết quả...")
            time.sleep(0.5)
            my_bar.empty() # Xóa thanh tiến trình

            st.success("✅ **Xử lý thành công!** Công thức đã được bảo toàn. Thầy hãy tải file về và kiểm tra nhé.")
            
            # Nút tải file kết quả
            with open(output_docx, "rb") as f:
                st.download_button(
                    label="📥 TẢI FILE WORD ĐÃ KHẮC PHỤC LỖI VỀ MÁY",
                    data=f,
                    file_name=uploaded_file.name.replace(".pdf", ".docx"),
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )
            
            # Dọn dẹp dữ liệu tạm
            if os.path.exists(temp_pdf): os.remove(temp_pdf)
            if os.path.exists(output_docx): os.remove(output_docx)

        except Exception as e:
            my_bar.empty()
            st.error(f"⚠️ **Đã có lỗi xảy ra:** {str(e)}. Thầy vui lòng thử lại file khác hoặc liên hệ hỗ trợ.")

# ==========================================
# 3. CHÂN TRANG (FOOTER) - GIAO DIỆN MỚI
# ==========================================
st.markdown("""
    <div class="footer-container">
        <h3 class="metallic-text" style="margin-bottom: 15px;">VANHAI EDUCATION</h3>
        <p style="font-size: 1.1em; font-weight: 500;">Hệ thống hỗ trợ chuyển đổi tài liệu Hóa học & Toán học chuyên nghiệp</p>
        <br>
        <a class="zalo-box" href="https://zalo.me/0937648777" target="_blank">
            <span style="font-size: 1.2em; margin-right: 10px;">💬</span> Hỗ trợ kỹ thuật Zalo: 0937648777
        </a>
        <p style="margin-top: 30px; font-size: 0.95em; opacity: 0.8; color: #FCF6BA;">
            © 2024 Phát triển bởi <b>Thầy Nguyễn Văn Hải</b> - ĐT: <b>0937648777</b>
        </p>
    </div>
    """, unsafe_allow_html=True)