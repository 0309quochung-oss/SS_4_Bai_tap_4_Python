so_may_man = 22;

regflag = 0;

for i in range(1, 6):
    du_doan = int(input("Nhập số của bạn: "));

    if du_doan == so_may_man:
        print("Chúc mừng! bạn đã đoán chính xác mã số may mắn!");
        regflag = 1;
        break;
    elif du_doan < so_may_man:
        print("Gợi ý: số của bạn nhỏ hơn mã số may mắn!");
    else:
        print("Gợi ý: số của bạn lớn hơn mã số may mắn!");
    
if regflag == 1:
    print("chúc mừng bạn đã trúng thưởng phần quà đặc biệt.");
else:
    print("Bạn đã hết lượt! chúc bạn may mắn lần sau.");

print("--- TRÒ CHƠI KẾT THÚC ---");