

import streamlit as st

# 定義計算函式，這些是你的核心邏輯
def get_bmi(height, weight):
    height /= 100
    bmi = weight / height ** 2
    return round(bmi, 1)

def get_bmr(sex, height, weight, age):
    if sex == "男":
            bmr = 66 + (13.7 * weight + 5 * height - 6.8 * age)
    else:
            bmr = 655 + (9.6 * weight + 1.8 * height - 4.7 * age)
    return round(bmr, 2)

def get_tdee(bmr, times):
    tdee = bmr * times
    tdee = round(tdee, 2)
    # 這裡缺少了 return tdee
    return tdee # 新增這一行

# --- Streamlit 介面程式碼 ---

st.title("綜合健康計算機")

# 讓使用者選擇計算項目
calculation_type = st.selectbox(
    "請選擇要計算的項目",
    ("BMI", "BMR", "TDEE")
)

# 使用者輸入欄位
st.subheader("請輸入您的個人資訊")
height = st.number_input("身高(公分)", min_value=0.0)
weight = st.number_input("體重(公斤)", min_value=0.0)
sex = st.selectbox("性別", ("男", "女"))
age = st.number_input("年齡", min_value=0)

# 確保 times 變數在任何情況下都有一個預設值
times =- 1.2

# 顯示不同項目時需要的額外輸入
if calculation_type == "TDEE":
    st.subheader("請選擇您的活動量")
    activity_level = st.selectbox(
        "活動量係數",
        (
            "久坐、幾乎沒運動",
            "每週低強度運動1~3天",
            "每週中強度運動3~5天",
            "每週高強度運動6~7天",
            "勞力密集工作或每天高強度訓練",
        )
    )
    # 將中文選項對應到數值
    times_mapping = {
        "久坐、幾乎沒運動": 1.2,
        "每週低強度運動1~3天": 1.375,
        "每週中強度運動3~5天": 1.55,
        "每週高強度運動6~7天": 1.725,
        "勞力密集工作或每天高強度訓練": 1.9,
    }
    times = times_mapping[activity_level]

# 顯示計算按鈕
if st.button("開始計算"):
    # 進行計算並顯示結果
    if height > 0 and weight > 0:
        if calculation_type == "BMI":
            bmi_result = get_bmi(height, weight)
            st.success(f"您的 BMI 為: **{bmi_result}**")

        elif calculation_type == "BMR":
            bmr_result = get_bmr(sex, height, weight, age)
            st.success(f"您的基礎代謝率(BMR)為**{bmr_result}** 大卡")

        elif calculation_type == "TDEE":
            bmr_result = get_bmr(sex, height, weight, age)
            tdee_result = get_tdee(bmr_result, times)
            st.success(f"您的基礎代謝率(BMR)為: **{bmr_result}** 大卡")
            st.success(f"您的總熱量消耗(TDEE)為: **{tdee_result}**")
    else:
        st.error("請輸入有效的身高和體重!")