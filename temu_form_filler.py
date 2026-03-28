"""
ระบบกรอก Google Form อัตโนมัติ
แบบสอบถามเรื่อง "ความพึงพอใจของผู้บริโภคในตลาดไทยต่อแพลตฟอร์ม Temu (วิทยานิพนธ์)"

วิธีใช้:
  pip install requests
  python temu_form_filler.py
"""

import requests
import random
import time
import sys

FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLScdPzNNxVgoZZxUBCFEn8xJ1NM_KALiVYLqEwZElMs6aolDug/formResponse"

# ================== คำถามและตัวเลือกทั้งหมด ==================

# ส่วนที่ 1: ข้อมูลทั่วไป (Page 0)

# Q1: เพศ (radio)
Q1_ENTRY = "entry.240696927"
Q1_OPTIONS = ["ชาย", "หญิง"]

# Q2: อายุ (radio)
Q2_ENTRY = "entry.2097718543"
Q2_OPTIONS = [
    "ต่ำกว่า 18 ปี",
    "18 – 25 ปี",
    "26 – 35 ปี",
    "36 – 45 ปี",
    "46 – 55 ปี",
    "56 – 60 ปี",
    "60 ปีขึ้นไป",
]

# Q3: อาชีพ (radio)
Q3_ENTRY = "entry.1054086872"
Q3_OPTIONS = [
    "นักเรียน/นักศึกษา",
    "พนักงานบริษัท",
    "ข้าราชการ/เจ้าหน้าที่รัฐ",
    "อาชีพอิสระ (Freelance)",
    "ธุรกิจส่วนตัว",
    "แม่บ้าน/พ่อบ้าน",
    "ผู้เกษียณอายุ",
]

# Q4: จังหวัด (text)
Q4_ENTRY = "entry.122021706"
Q4_PROVINCES = [
    "กรุงเทพ", "นนทบุรี", "ปทุมธานี", "สมุทรปราการ", "ชลบุรี",
    "เชียงใหม่", "เชียงราย", "ขอนแก่น", "นครราชสีมา", "ภูเก็ต",
    "สงขลา", "สุราษฎร์ธานี", "อุดรธานี", "พิษณุโลก", "นครสวรรค์",
    "ระยอง", "สระบุรี", "พระนครศรีอยุธยา", "ลำปาง", "นครปฐม",
    "สมุทรสาคร", "ราชบุรี", "กาญจนบุรี", "ลพบุรี", "ตรัง",
    "หาดใหญ่", "อุบลราชธานี", "มหาสารคาม", "บุรีรัมย์", "สุรินทร์",
]

# Q5: รายได้ต่อเดือน (radio)
Q5_ENTRY = "entry.1526733585"
Q5_OPTIONS = [
    "ไม่มีรายได้",
    "ต่ำกว่า 10,000 บาท",
    "10,000 – 20,000 บาท",
    "20,001 – 30,000 บาท",
    "30,001 – 50,000 บาท",
    "50,000 บาทขึ้นไป",
]

# Q6: ความถี่ซื้อสินค้าออนไลน์ (radio)
Q6_ENTRY = "entry.1271831513"
Q6_OPTIONS = [
    "บ่อยมาก (3 ครั้งขึ้นไปต่อสัปดาห์)",
    "ค่อนข้างบ่อย (1–2 ครั้งต่อสัปดาห์)",
    "ปลานกลาง (1–3 ครั้งต่อเดือน)",
    "นานๆ ครั้ง (ประมาณ 3 เดือนครั้ง)",
    "น้อยมาก (ประมาณ 6 เดือนครั้ง)",
    "ไม่เคยเลย",
]

# Q7: แพลตฟอร์มอีคอมเมิร์ซ (checkbox, max 3)
Q7_ENTRY = "entry.1810662391"
Q7_OPTIONS = [
    "Shopee",
    "Lazada",
    "TikTok Shop",
    "Temu",
    "JD Central",
    "โซเชียลมีเดีย (เช่น Facebook, Instagram, Line ฯลฯ)",
]

# Q8: ปัจจัยเลือก platform (checkbox, max 3)
Q8_ENTRY = "entry.1297919296"
Q8_OPTIONS = [
    "ราคา",
    "คุณภาพสินค้า",
    "ความเร็วในการจัดส่ง",
    "บริการหลังการขาย",
    "ความน่าเชื่อถือของแพลตฟอร์ม",
    "ความหลากหลายของสินค้า",
    "ช่องทางการชำระเงิน",
    "ค่าจัดส่งต่ำ (หรือส่งฟรี)",
]

# Q9: รู้จัก Temu หรือไม่ (radio - branching)
Q9_ENTRY = "entry.1484075101"
Q9_OPTIONS = [
    "รู้จักและเคยใช้งานแล้ว",
    "รู้จักแต่ยังไม่เคยใช้",
    "ไม่เคยได้ยินชื่อมาก่อน",
]

# ================== Branch B: รู้จักแต่ยังไม่เคยใช้ (Page 1) ==================

# Q10b: ช่องทางที่รู้จัก Temu (checkbox)
Q10B_ENTRY = "entry.1847303734"
Q10B_OPTIONS = [
    "โซเชียลมีเดีย (เช่น Facebook, TikTok, YouTube)",
    "เพื่อน/คนรู้จักแนะนำ",
    "โฆษณาออนไลน์",
    "Search Engine (เช่น Google)",
    "โฆษณาออฟไลน์ (เช่น ป้ายในห้างสรรพสินค้า, รถไฟฟ้า ฯลฯ)",
    "Influencer / Blogger แนะนำ",
]

# Q11b: เหตุใดยังไม่ใช้ Temu (checkbox, max 3)
Q11B_ENTRY = "entry.55544695"
Q11B_OPTIONS = [
    "ไม่ไว้วางใจแพลตฟอร์ม/กังวลเรื่องความปลอดภัย",
    "อินเทอร์เฟซใช้งานยากหรือไม่เป็นมิตรกับผู้ใช้",
    "กังวลเรื่องคุณภาพสินค้า",
    "พื้นที่จัดส่งครอบคลุมน้อย",
    "ค่าส่งคืนสินค้าแพง/ขั้นตอนยุ่งยาก",
    "การปรับให้เข้ากับผู้ใช้ในประเทศไทยยังไม่ดีพอ (เช่น ภาษาไทยในแอป/เว็บไซต์ หรือการบริการลูกค้า)",
    "การจัดส่งช้าเกินไป",
    "คุ้นเคย/พอใจกับแพลตฟอร์มอื่นอยู่แล้ว",
    "ช่องทางชำระเงินไม่สะดวก",
    "ยังไม่รู้จักแพลตฟอร์มมากพอ",
    "ยังไม่มีความต้องการที่อยากใช้ในตอนนี้",
]

# ================== Branch A: รู้จักและเคยใช้งานแล้ว (Page 2 + Page 3) ==================

# Q10a: ช่องทางที่รู้จัก Temu (checkbox)
Q10A_ENTRY = "entry.708846655"
Q10A_OPTIONS = [
    "โซเชียลมีเดีย (เช่น Facebook, TikTok, YouTube)",
    "เพื่อน/คนรู้จักแนะนำ",
    "โฆษณาออนไลน์",
    "Search Engine (เช่น Google)",
    "โฆษณาออฟไลน์ (เช่น ป้ายในห้างสรรพสินค้า, รถไฟฟ้า ฯลฯ)",
    "Influencer / Blogger แนะนำ",
]

# Scale questions Q11a-Q17a (1-5)
SCALE_ENTRIES = {
    "Q11a_ราคาถูก": "entry.1089886415",
    "Q12a_หลากหลาย": "entry.366710101",
    "Q13a_สะดวก": "entry.1150878253",
    "Q14a_คุณภาพ": "entry.1350056393",
    "Q15a_จัดส่ง": "entry.311850384",
    "Q16a_หลังการขาย": "entry.1181772791",
    "Q17a_ความวางใจ": "entry.947448020",
}

# Q18: ความพึงพอใจโดยรวม (radio)
Q18_ENTRY = "entry.1996093116"
Q18_OPTIONS = [
    "พึงพอใจมากที่สุด",
    "พึงพอใจ",
    "ปานกลาง",
    "ไม่พึงพอใจ",
    "ไม่พึงพอใจอย่างยิ่ง",
]

# Q19: ตั้งใจใช้ต่อ (radio)
Q19_ENTRY = "entry.689135962"
Q19_OPTIONS = [
    "แน่นอน",
    "น่าจะใช้",
    "ไม่แน่ใจ",
    "คงไม่ใช้",
    "ไม่ใช้แน่นอน",
]

# Q20: ประเภทสินค้า (checkbox, max 3)
Q20_ENTRY = "entry.982790879"
Q20_OPTIONS = [
    "เสื้อผ้าและแฟชั่น (เช่น เสื้อผ้าชาย/หญิง, เครื่องประดับ)",
    "ของใช้ในบ้านและของใช้ทั่วไป (เช่น ของตกแต่งบ้าน, อุปกรณ์ครัว)",
    "เครื่องใช้ไฟฟ้าขนาดเล็ก (เช่น พัดลม, เครื่องใช้ไฟฟ้าในครัว)",
    "เครื่องสำอางและผลิตภัณฑ์ดูแลตัวเอง",
    "สินค้าดิจิทัลและอิเล็กทรอนิกส์ (เช่น อุปกรณ์เสริมโทรศัพท์, IT Gadgets)",
    "สินค้าแม่และเด็ก",
    "อาหารและของขบเคี้ยว",
    "กีฬาและกิจกรรมกลางแจ้ง",
    "สินค้าสัตว์เลี้ยง",
    "หนังสือและเครื่องเขียน/อุปกรณ์สำนักงาน",
    "อุปกรณ์ยานยนต์",
]

# Q21: ปัญหาที่พบ (checkbox, max 3)
Q21_ENTRY = "entry.1681712242"
Q21_OPTIONS = [
    "การจัดส่งช้าหรือส่งไม่ตรงตามกำหนด",
    "คุณภาพสินค้า",
    "สินค้าไม่ตรงกับเทรนด์ไทยในปัจจุบัน (เช่น เครื่องสำอาง, เสื้อผ้า)",
    "สินค้าที่ได้รับไม่ตรงกับรูปภาพหรือคำอธิบายบนหน้าเว็บ",
    "รีวิวหลังการซื้อไม่น่าเชื่อถือหรือน้อย",
    "การบริการลูกค้าไม่ดี/ตอบกลับช้า",
    "นโยบายการคืน/เปลี่ยนสินค้าไม่ชัดเจนหรือยุ่งยาก",
    "ช่องทางการชำระเงินไม่สะดวกหรือไม่หลากหลาย",
    "ข้อมูลสินค้าไม่ถูกต้อง (เช่น ไซส์เสื้อผ้า)",
    "เมนูในแอป/แพลตฟอร์มใช้งานยาก",
    "โปรโมชั่น/คูปองมีเงื่อนไขซับซ้อน",
    "ไม่เคยพบปัญหา",
]

# Q22: จุดแข็งของ Temu (radio)
Q22_ENTRY = "entry.1917043225"
Q22_OPTIONS = [
    "ราคาถูก",
    "การจัดส่งที่รวดเร็ว",
    "สินค้าหลากหลาย",
    "อินเทอร์เฟซใช้งานง่าย",
    "โปรโมชั่น/ส่วนลดเยอะและน่าสนใจ",
    "ไม่แน่ใจ",
    "ช่องทางการชำระเงินสะดวกและหลากหลาย",
]

# Q23: ข้อเสนอแนะ (text)
Q23_ENTRY = "entry.880266257"
Q23_SUGGESTIONS = [
    "อยากให้ปรับปรุงภาษาไทยในแอปให้ดีขึ้น บางจุดแปลไม่เป็นธรรมชาติ",
    "ควรมีโปรโมชั่นสำหรับลูกค้าในไทยมากขึ้น",
    "ระบบจัดส่งควรเร็วกว่านี้ บางครั้งรอนานมาก",
    "อยากให้มีช่องทางชำระเงินผ่านพร้อมเพย์หรือ Mobile Banking มากขึ้น",
    "ควรเพิ่มรีวิวจากผู้ใช้ชาวไทยให้มากกว่านี้",
    "สินค้าบางอย่างคุณภาพไม่ตรงกับรูป ควรปรับปรุง",
    "อยากให้มีฟีเจอร์เปรียบเทียบราคากับแพลตฟอร์มอื่น",
    "ดีค่ะ ราคาถูกดี ชอบ",
    "ควรมีบริการลูกค้าภาษาไทย",
    "อยากให้เพิ่มสินค้าที่ตรงกับเทรนด์ไทยมากขึ้น",
    "-",
    "ไม่มี",
]


def random_pick(options, max_count):
    """สุ่มเลือกจากตัวเลือก จำนวน 1 ถึง max_count รายการ"""
    count = random.randint(1, min(max_count, len(options)))
    return random.sample(options, count)


def build_common_data():
    """สร้างข้อมูลส่วนที่ 1 (ข้อมูลทั่วไป) ที่ใช้ร่วมกันทุก Branch"""
    data = []
    data.append((Q1_ENTRY, random.choice(Q1_OPTIONS)))
    data.append((Q2_ENTRY, random.choice(Q2_OPTIONS)))
    data.append((Q3_ENTRY, random.choice(Q3_OPTIONS)))
    data.append((Q4_ENTRY, random.choice(Q4_PROVINCES)))
    data.append((Q5_ENTRY, random.choice(Q5_OPTIONS)))
    data.append((Q6_ENTRY, random.choice(Q6_OPTIONS)))
    for val in random_pick(Q7_OPTIONS, 3):
        data.append((Q7_ENTRY, val))
    for val in random_pick(Q8_OPTIONS, 3):
        data.append((Q8_ENTRY, val))
    return data


def build_branch_a_data():
    """Branch A: รู้จักและเคยใช้งานแล้ว"""
    data = build_common_data()

    # Q9: เลือก "รู้จักและเคยใช้งานแล้ว"
    data.append((Q9_ENTRY, Q9_OPTIONS[0]))

    # Q10a: ช่องทางที่รู้จัก
    for val in random_pick(Q10A_OPTIONS, 3):
        data.append((Q10A_ENTRY, val))

    # Scale Q11a-Q17a (1-5)
    for key, entry in SCALE_ENTRIES.items():
        data.append((entry, str(random.randint(1, 5))))

    # Q18: ความพึงพอใจโดยรวม
    data.append((Q18_ENTRY, random.choice(Q18_OPTIONS)))

    # Q19: ตั้งใจใช้ต่อ
    data.append((Q19_ENTRY, random.choice(Q19_OPTIONS)))

    # Q20: ประเภทสินค้า (checkbox, max 3)
    for val in random_pick(Q20_OPTIONS, 3):
        data.append((Q20_ENTRY, val))

    # Q21: ปัญหา (checkbox, max 3)
    for val in random_pick(Q21_OPTIONS, 3):
        data.append((Q21_ENTRY, val))

    # Q22: จุดแข็ง
    data.append((Q22_ENTRY, random.choice(Q22_OPTIONS)))

    # Q23: ข้อเสนอแนะ
    data.append((Q23_ENTRY, random.choice(Q23_SUGGESTIONS)))

    data.append(("pageHistory", "0,2,3"))
    return data


def build_branch_b_data():
    """Branch B: รู้จักแต่ยังไม่เคยใช้"""
    data = build_common_data()

    # Q9: เลือก "รู้จักแต่ยังไม่เคยใช้"
    data.append((Q9_ENTRY, Q9_OPTIONS[1]))

    # Q10b: ช่องทางที่รู้จัก
    for val in random_pick(Q10B_OPTIONS, 3):
        data.append((Q10B_ENTRY, val))

    # Q11b: เหตุใดยังไม่ใช้ (max 3)
    for val in random_pick(Q11B_OPTIONS, 3):
        data.append((Q11B_ENTRY, val))

    data.append(("pageHistory", "0,1"))
    return data


def build_branch_c_data():
    """Branch C: ไม่เคยได้ยินชื่อมาก่อน"""
    data = build_common_data()

    # Q9: เลือก "ไม่เคยได้ยินชื่อมาก่อน"
    data.append((Q9_ENTRY, Q9_OPTIONS[2]))

    data.append(("pageHistory", "0"))
    return data


def submit_form(data, attempt_num):
    """ส่งแบบฟอร์ม"""
    data.append(("fvv", "1"))
    data.append(("partialResponse", "[null,null,null]"))
    data.append(("fbzx", str(random.randint(1000000000000000000, 9999999999999999999))))

    headers = {
        "Content-Type": "application/x-www-form-urlencoded",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        "Referer": "https://docs.google.com/forms/d/e/1FAIpQLScdPzNNxVgoZZxUBCFEn8xJ1NM_KALiVYLqEwZElMs6aolDug/viewform",
        "Origin": "https://docs.google.com",
    }

    try:
        response = requests.post(FORM_URL, data=data, headers=headers, timeout=30)
        if response.status_code == 200:
            print(f"  [#{attempt_num}] OK - ส่งสำเร็จ (HTTP {response.status_code})")
            return True
        else:
            print(f"  [#{attempt_num}] FAIL - ล้มเหลว (HTTP {response.status_code})")
            return False
    except requests.RequestException as e:
        print(f"  [#{attempt_num}] FAIL - Error: {e}")
        return False


def main():
    print("=" * 60)
    print("  ระบบกรอก Google Form อัตโนมัติ")
    print("  แบบสอบถามความพึงพอใจต่อแพลตฟอร์ม Temu")
    print("=" * 60)
    print()

    try:
        count = int(input("จำนวนครั้งที่ต้องการส่ง (default=1): ").strip() or "1")
    except ValueError:
        count = 1

    if count < 1:
        count = 1

    print()
    print("เลือกเส้นทางคำตอบ:")
    print("  1 = รู้จักและเคยใช้งานแล้ว (ตอบครบทุกข้อ)")
    print("  2 = รู้จักแต่ยังไม่เคยใช้")
    print("  3 = ไม่เคยได้ยินชื่อมาก่อน")
    print("  4 = สุ่มทุกเส้นทาง (random)")
    print()

    try:
        branch_choice = int(input("เลือก (default=1): ").strip() or "1")
    except ValueError:
        branch_choice = 1

    print()
    print(f"กำลังส่งแบบฟอร์ม {count} ครั้ง...")
    print("-" * 40)

    success_count = 0
    fail_count = 0

    for i in range(1, count + 1):
        if branch_choice == 1:
            data = build_branch_a_data()
            branch_name = "A (เคยใช้ Temu)"
        elif branch_choice == 2:
            data = build_branch_b_data()
            branch_name = "B (รู้จักแต่ไม่เคยใช้)"
        elif branch_choice == 3:
            data = build_branch_c_data()
            branch_name = "C (ไม่เคยได้ยิน)"
        else:
            r = random.choices([1, 2, 3], weights=[55, 30, 15])[0]
            if r == 1:
                data = build_branch_a_data()
                branch_name = "A (เคยใช้ Temu)"
            elif r == 2:
                data = build_branch_b_data()
                branch_name = "B (รู้จักแต่ไม่เคยใช้)"
            else:
                data = build_branch_c_data()
                branch_name = "C (ไม่เคยได้ยิน)"

        print(f"  [{i}/{count}] Branch {branch_name}")

        if submit_form(data, i):
            success_count += 1
        else:
            fail_count += 1

        if i < count:
            delay = random.uniform(1.0, 3.0)
            time.sleep(delay)

    print("-" * 40)
    print(f"สรุป: สำเร็จ {success_count}/{count} | ล้มเหลว {fail_count}/{count}")
    print()


if __name__ == "__main__":
    main()
