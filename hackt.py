
student_data = [
    {"id": "SV001","name": "Nguyen Van A","score": {"math":8.5,"physic":7.0,"chemistry":9.0},"avg":8.17,"type":"Giỏi"},
    {"id": "SV002","name": "Nguyen Van B","score": {"math":8.5,"physic":7.0,"chemistry":9.0},"avg":8.17,"type":"Giỏi"},
    {"id": "SV003","name": "Nguyen Van C","score": {"math":8.5,"physic":7.0,"chemistry":9.0},"avg":8.17,"type":"Giỏi"},
]

def avg_score(score_data):
    sum = 0

    for score in score_data.values():
        try:
            sum += score
        except:
            print("Lỗi dữ liệu, bỏ qua")
    
    return round(sum/len(score_data))

def type_student(score):
    try:
        score = float(score)
    except:
        return "Lỗi, điểm sai kiểu dữ liệu"
    
    if score < 5:
        return "Yếu"
    elif score < 7:
        return "Trung bình"
    elif score < 8:
        return "Khá"
    elif score < 10:
        return "Giỏi"
    
    return "Out of range"

def get_data_index(data_in,data_id):
    for i,data in enumerate(data_in):
        if data["id"] == data_id:
            return i
    return -1

def view_signal_data(index,singal_data):
    return f"{index}.[{singal_data["id"]}] {singal_data["name"]} | Score: Toán - {singal_data["score"]["math"]}, Vật lý - {singal_data["score"]["physic"]}, Hóa học - {singal_data["score"]["chemistry"]} | Avg: {singal_data["avg"]} | type: {singal_data["type"]}"

def view_data(data_in):
    for i,data in enumerate(data_in):
        print(i+1,data)

def add_data(data_in,data_add):

    if get_data_index(data_in,data_add["id"]) >= 0:
        return "Lỗi, học sinh đã tồn tại"
    
    score_avg = avg_score(data_add["score"])
    student_type = type_student(score_avg)

    data_add["avg"] = score_avg
    data_add["type"] = student_type

    data_in.append(data_add)
    return "Thêm thành công!"

def update_data(data_in,data_id,new_score):
    data_index = get_data_index(data_in,data_id)
    if data_index < 0:
        return "Lỗi, học sinh không tồn tại"
    
    score_avg = avg_score(new_score)
    student_type = type_student(score_avg)
    data_in[data_index]["score"] = new_score
    data_in[data_index]["avg"] = score_avg
    data_in[data_index]["type"] = student_type
    return "Cập nhật thành công!!!!!"
    
def delete_data(data_in,data_id):
    data_index = get_data_index(data_in,data_id)
    if data_index < 0:
        return "Lỗi, học sinh không tồn tại"
    
    if input("Bạn có muốn xóa không(c/k): ") == "c":
        data_in.pop(data_index)
        return "Đã xóa thành công"


def find_data(data_in,keyword):
    
    data_index = get_data_index(data_in,keyword)
    if data_index >= 0:
        print(view_signal_data(1,data_in[data_index]))
        return "Đã tìm được!"
    
    keyword.title()
    find = False
    for i,data in enumerate(data_in):
        if data["name"].find(keyword) >= 0:
            print(view_signal_data(1,data_in[i]))
            find = True
    if not find:
        return "Không tìm thấy!"

def data_analysis(data_in):
    stats = {
        "Yếu":0,
        "Trung bình":0,
        "Khá":0,
        "Giỏi":0
    }

    for data in data_in:
        try:
            stats[data["type"]] += 1
        except:
            print("Lỗi dữ liệu, bỏ qua")
    
    return stats


while True:
    select = input("""
1.Hiển thị danh sách sinh viên
2.Tiếp nhận sinh viên
3.Cập nhật kết quả học tập
4.Xoá sinh viên 
5.Tìm kiếm sinh viên
6.Thống kê điểm TB
7.Thoát
Lựa chọn của bạn: """)
    
    match select:
        case "1":
            view_data(student_data)
        case "2":
            id_in = None
            name_in = None
            scores = {"math":0,"physic":0,"chemistry":0}

            while True:
                id_in = input("Nhập vào id của hs: ").strip().upper()
                if not id_in:
                    print("Lỗi id không được để trống")
                break

            while True:
                name_in = input("Nhập vào tên của hs: ").strip().upper()
                if not name_in:
                    print("Lỗi name_in không được để trống")
                break

            for i,score in scores.items():
                while True:
                    try:
                        score = float(input(f"Nhập vào điểm của môn {i}: "))
                        if not (score >= 0.0 or score <= 10.0):
                            raise Exception("Out of range")
                        scores[i] = score
                        break
                    except:
                        print("Lỗi dữ liệu, điểm phải là số và từ 0-10")
            
            print(add_data(student_data,{"id":id_in,"name":name_in,"score":scores}))

        case "3":
            id_in = None
            scores = {"math":0,"physic":0,"chemistry":0}

            while True:
                id_in = input("Nhập vào id của hs: ").strip().upper()
                if not id_in:
                    print("Lỗi id không được để trống")
                break

            for i,score in scores.items():
                while True:
                    try:
                        score = float(input(f"Nhập vào điểm của môn {i}: "))
                        if not (score >= 0.0 or score <= 10.0):
                            raise Exception("Out of range")
                        scores[i] = score
                        break
                    except:
                        print("Lỗi dữ liệu, điểm phải là số và từ 0-10")
            
            update_data(student_data,id_in,scores)
        
        case "4":
            id_in = None

            while True:
                id_in = input("Nhập vào id của hs: ").strip().upper()
                if not id_in:
                    print("Lỗi id không được để trống")
                break

            delete_data(student_data,id_in)
        case "5":
            keyword = None

            while True:
                keyword = input("Nhập vào id hoặc tên của hs: ").strip()
                if not keyword:
                    print("Lỗi id không được để trống")
                break

            print(find_data(student_data,keyword))
        
        case "6":
            print("\nTổng: ",len(student_data))
            for i,v in data_analysis(student_data).items():
                print(i,":",v)
        case "7":
            print("Đã thoát")
            break