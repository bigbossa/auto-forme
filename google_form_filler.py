"""
ระบบกรอก Google Form อัตโนมัติ
แบบสอบถามเรื่อง "การวิเคราะห์สถานการณ์การเผยแพร่ของมินิซีรีส์จีน (Micro-drama) ในประเทศไทย"

วิธีใช้:
  pip install requests
  python google_form_filler.py
"""

import requests
import random
import time
import sys

FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSf68V1hVub88UA2xiwJT5QQ7cHawZlfl2QPHnPsDRcewcoRcQ/formResponse"

# ================== คำถามและตัวเลือกทั้งหมด ==================

# ส่วนที่ 1: ข้อมูลทั่วไป
Q1_ENTRY = "entry.594432425"
Q1_OPTIONS = ["ชาย", "หญิง"]

Q2_ENTRY = "entry.1320254065"
Q2_OPTIONS = ["13-18 ปี", "19-24 ปี", "25-34 ปี", "35-44 ปี", "45 -59 ปี", "60 ปีขึ้นไป"]

Q3_ENTRY = "entry.1903533861"
Q3_OPTIONS = ["นักเรียน/นักศึกษา", "ข้าราชการ/พนักงานรัฐวิสาหกิจ", "พนักงานบริษัทเอกชน", "ธุรกิจส่วนตัว/อาชีพอิสระ"]

Q4_ENTRY = "entry.365233644"
Q4_OPTIONS = [
    "ไม่มีพื้นฐานเลย / ไม่ได้ภาษาจีนเลย",
    "รู้คำศัพท์พื้นฐานง่าย ๆ เท่านั้น",
    "สามารถสื่อสารในชีวิตประจำวันเบื้องต้นได้",
    "สื่อสารได้ค่อนข้างคล่องแคล่ว",
    "สื่อสารได้อย่างคล่องแคล่วมาก (ระดับใกล้เคียงเจ้าของภาษา)",
]

# ส่วนที่ 2: พฤติกรรมการรับชม
Q5_ENTRY = "entry.353663402"
Q5_OPTIONS = [
    "เคยรับชม และปัจจุบันยังคงรับชมอยู่",
    "เคยรับชมในอดีต แต่ปัจจุบันไม่ได้รับชมแล้ว",
    "ไม่เคยรับชมเลย",
]

# Q6: สำหรับคนที่ไม่เคยรับชม (checkbox, สูงสุด 3)
Q6_ENTRY = "entry.322466631"
Q6_OPTIONS = [
    "ไม่ทราบช่องทางการรับชม",
    "ไม่สนใจรายการของจีน",
    "มีอุปสรรคด้านภาษา (ไม่มีพากย์ไทย/ไม่มีซับไทย)",
    "ไม่ชอบรูปแบบเนื้อหาของมินิซีรีส์",
]

# Q7: สำหรับคนที่เลิกรับชม (checkbox, สูงสุด 3)
Q7_ENTRY = "entry.302907950"
Q7_OPTIONS = [
    "เนื้อเรื่องซ้ำซากจำเจ ดูเยอะแล้วรู้สึกไม่มีอะไรแปลกใหม่",
    "ไม่ค่อยเห็นด้วยกับค่านิยมที่นำเสนอในเรื่อง",
    "มีเนื้อหาประเภทอื่นที่น่าสนใจกว่า/อยากดูมากกว่า",
    "รู้สึกว่าเสียเวลา และต้องการลดเวลาการรับชมลง",
]

# Q8: รู้จักผ่านช่องทางใด (checkbox, สูงสุด 2)
Q8_ENTRY = "entry.278631380"
Q8_OPTIONS = [
    "ระบบอัลกอริทึมแนะนำอัตโนมัติบนโซเชียลมีเดีย (เช่น โฆษณาบน Facebook, TikTok, Instagram และ YouTube)",
    "บล็อกเกอร์/อินฟลูเอนเซอร์แนะนำ",
    "เพื่อน/ครอบครัวแนะนำ",
    "ค้นหาด้วยตนเอง",
]

# Q9: แพลตฟอร์ม (checkbox, สูงสุด 2)
Q9_ENTRY = "entry.206404825"
Q9_OPTIONS = [
    "TikTok",
    "Facebook(Facebook Reels/Watch)",
    "Youtube",
    "แอปพลิเคชันสำหรับมินิซีรีส์โดยเฉพาะ (เช่น Reelshort, DramaBox เป็นต้น)",
    "แพลตฟอร์มสตรีมมิ่งวิดีโอ (เช่น WeTV, iQIYI, YOUKU เป็นต้น)",
]

# Q10: ความถี่ (radio)
Q10_ENTRY = "entry.1668772951"
Q10_OPTIONS = [
    "1-2 ครั้งต่อสัปดาห์",
    "3-5 ครั้งต่อสัปดาห์",
    "6-7 ครั้งต่อสัปดาห์",
    "ดูหลายครั้งต่อวัน",
]

# Q11: รูปแบบการรับชม (radio)
Q11_ENTRY = "entry.740435385"
Q11_OPTIONS = [
    "พากย์ไทย + ซับไทย",
    "พากย์ไทย + ไม่มีซับไตเติล",
    "พากย์ไทย + ซับจีน",
    "เสียงจีนต้นฉบับ + ซับไทย",
    "เสียงจีนต้นฉบับ + ซับจีน",
    "เสียงจีนต้นฉบับ + ซับสองภาษา (จีน-ไทย)",
    "เสียงจีนต้นฉบับ + ไม่มีซับไตเติล",
]

# ส่วนที่ 3: ความชอบด้านเนื้อหาและแรงจูงใจ

# Q12: แนวที่ชอบ (checkbox, สูงสุด 3)
Q12_ENTRY = "entry.1082001322"
Q12_OPTIONS = [
    "ความรัก / โรแมนติก",
    "แนวเศรษฐี / ชีวิตหรู / พลิกชีวิตหรือสถานการณ์",
    "แก้แค้น / ดราม่าหนัก / นอกใจ",
    "สืบสวน / อาชญากรรม / ระทึกขวัญ",
    "แฟนตาซี / เกิดใหม่ / ทะลุมิติ",
    "ครอบครัว / ชีวิตแต่งงาน",
    "วัยรุ่น / ชีวิตในรั้วโรงเรียน",
    "ย้อนยุค / กำลังภายใน",
    "ตลก / ชีวิตประจำวัน",
]

# Q13: เหตุผลหลัก (checkbox, สูงสุด 2)
Q13_ENTRY = "entry.1011855895"
Q13_OPTIONS = [
    "การดำเนินเรื่องรวดเร็ว",
    "เนื้อเรื่องสนุก น่าติดตาม",
    "แต่ละตอนใช้เวลาสั้น (สะดวกในการรับชมช่วงเวลาว่างสั้นๆ)",
    "สนใจในวัฒนธรรมหรือภาษาจีน",
    "ชื่นชอบการแสดงของนักแสดง",
    "ดูเพื่อฆ่าเวลา",
]

# ส่วนที่ 4: ทัศนคติ (Linear scale 1-5)
SCALE_ENTRIES = {
    "Q14": "entry.337504843",   # คุณค่าทางอารมณ์
    "Q15": "entry.1360693033",  # ลืมความกังวล
    "Q16": "entry.542642139",   # ดูต่อเนื่อง
    "Q17": "entry.718819912",   # แนะนำ
    "Q18": "entry.649747870",   # ใช้จ่ายเงิน
    "Q19": "entry.1961161109",  # วัฒนธรรม
    "Q20": "entry.291376313",   # สนใจวัฒนธรรมจีน
    "Q21": "entry.207334788",   # ความรู้สึกดีต่อจีน
    "Q22": "entry.782192700",   # ได้รับความนิยม
}

# ส่วนที่ 5: ข้อเสนอแนะ

# Q23: ปัจจัยส่งเสริม (checkbox, สูงสุด 3)
Q23_ENTRY = "entry.419634878"
Q23_OPTIONS = [
    "เนื้อหาดำเนินเรื่องเร็ว ความยาวสั้น สอดคล้องกับพฤติกรรมการดูแบบใช้เวลาสั้น ๆ",
    "เนื้อเรื่องสนุกและดึงดูดใจ",
    "คุณภาพการผลิตดี",
    "ระบบแนะนำของแพลตฟอร์ม (เช่น อัลกอริทึมของ TikTok, Facebook, Instagram ฯลฯ)",
    "มีซับไตเติลหรือการแปลที่ช่วยลดความยากในการทำความเข้าใจ",
    "วัฒนธรรมมีความใกล้เคียงกัน ทำให้เข้าใจง่าย",
    "การเผยแพร่ผ่านโซเชียลมีเดีย (เช่น การแชร์ การพูดคุยถกเถียงกัน)",
    "ดูฟรีหรือราคาเข้าถึงได้สมเหตุสมผล",
    "นักแสดงแสดงได้ดี",
]

# Q24: อุปสรรค (checkbox, สูงสุด 3)
Q24_ENTRY = "entry.185784002"
Q24_OPTIONS = [
    "เนื้อเรื่องน่าเบื่อ จำเจ",
    "คุณภาพการผลิตไม่ดี",
    "ภาพ/เอฟเฟกต์เวอร์หรือดูเกินจริงเกินไป",
    "นักแสดงแสดงไม่ดี",
    "ความแตกต่างทางวัฒนธรรมทำให้เข้าใจยาก",
    "เข้าถึงแพลตฟอร์มได้ยาก (ถูกจำกัดการเข้าถึงหรือไม่คุ้นเคยกับแพลตฟอร์ม)",
    "โฆษณาเยอะเกินไป",
    "ราคาสูงเกินไป",
    "การโปรโมท/การตลาดในไทยยังไม่เพียงพอ",
]

# Q25: ข้อเสนอแนะ (text)
Q25_ENTRY = "entry.1908834955"
Q25_SUGGESTIONS = [
    "อยากให้มีซับไทยที่แปลได้ดีกว่านี้ บางทีแปลไม่ค่อยตรงความหมาย",
    "เนื้อเรื่องควรหลากหลายกว่านี้ ไม่ใช่แค่แนวรักโรแมนติกอย่างเดียว",
    "อยากให้มีแพลตฟอร์มรวมมินิซีรีส์จีนในไทยโดยเฉพาะ",
    "คุณภาพการผลิตควรดีขึ้น เอฟเฟกต์บางอันดูเกินจริงไป",
    "ราคาควรเข้าถึงง่ายกว่านี้ หรือมีตอนฟรีให้ดูมากขึ้น",
    "อยากให้โปรโมทผ่านโซเชียลมีเดียในไทยมากขึ้น",
    "ถ้ามีพากย์ไทยคุณภาพดีจะดีมาก จะทำให้เข้าถึงคนไทยได้มากขึ้น",
    "ควรมีความหลากหลายของนักแสดงและเนื้อเรื่อง",
    "อยากให้มีตัวเลือกความยาวหลากหลาย ทั้งแบบสั้นมากและยาวขึ้นหน่อย",
    "ดีอยู่แล้วค่ะ ชอบดูมาก สนุกดี",
    "-",
    "ไม่มี",
]


def random_pick(options, max_count):
    """สุ่มเลือกจากตัวเลือก จำนวน 1 ถึง max_count รายการ"""
    count = random.randint(1, min(max_count, len(options)))
    return random.sample(options, count)


def build_branch_a_data():
    """สร้างข้อมูลสำหรับ Branch A: เคยรับชม และปัจจุบันยังคงรับชมอยู่"""
    data = []

    # ส่วนที่ 1
    data.append((Q1_ENTRY, random.choice(Q1_OPTIONS)))
    data.append((Q2_ENTRY, random.choice(Q2_OPTIONS)))
    data.append((Q3_ENTRY, random.choice(Q3_OPTIONS)))
    data.append((Q4_ENTRY, random.choice(Q4_OPTIONS)))

    # Q5
    data.append((Q5_ENTRY, Q5_OPTIONS[0]))

    # ส่วนที่ 2 (ผู้รับชมปัจจุบัน)
    for val in random_pick(Q8_OPTIONS, 2):
        data.append((Q8_ENTRY, val))
    for val in random_pick(Q9_OPTIONS, 2):
        data.append((Q9_ENTRY, val))
    data.append((Q10_ENTRY, random.choice(Q10_OPTIONS)))
    data.append((Q11_ENTRY, random.choice(Q11_OPTIONS)))

    # ส่วนที่ 3
    for val in random_pick(Q12_OPTIONS, 3):
        data.append((Q12_ENTRY, val))
    for val in random_pick(Q13_OPTIONS, 2):
        data.append((Q13_ENTRY, val))

    # ส่วนที่ 4 (scale 1-5)
    for key, entry in SCALE_ENTRIES.items():
        data.append((entry, str(random.randint(1, 5))))

    # ส่วนที่ 5
    for val in random_pick(Q23_OPTIONS, 3):
        data.append((Q23_ENTRY, val))
    for val in random_pick(Q24_OPTIONS, 3):
        data.append((Q24_ENTRY, val))
    data.append((Q25_ENTRY, random.choice(Q25_SUGGESTIONS)))

    data.append(("pageHistory", "0,1,4,5,6,7,8"))
    return data


def build_branch_b_data():
    """สร้างข้อมูลสำหรับ Branch B: เคยรับชมในอดีต แต่ปัจจุบันไม่ได้รับชมแล้ว"""
    data = []

    # ส่วนที่ 1
    data.append((Q1_ENTRY, random.choice(Q1_OPTIONS)))
    data.append((Q2_ENTRY, random.choice(Q2_OPTIONS)))
    data.append((Q3_ENTRY, random.choice(Q3_OPTIONS)))
    data.append((Q4_ENTRY, random.choice(Q4_OPTIONS)))

    # Q5
    data.append((Q5_ENTRY, Q5_OPTIONS[1]))

    # Q7: สาเหตุเลิกรับชม
    for val in random_pick(Q7_OPTIONS, 3):
        data.append((Q7_ENTRY, val))

    # ส่วนที่ 5
    for val in random_pick(Q23_OPTIONS, 3):
        data.append((Q23_ENTRY, val))
    for val in random_pick(Q24_OPTIONS, 3):
        data.append((Q24_ENTRY, val))
    data.append((Q25_ENTRY, random.choice(Q25_SUGGESTIONS)))

    data.append(("pageHistory", "0,1,3,7,8"))
    return data


def build_branch_c_data():
    """สร้างข้อมูลสำหรับ Branch C: ไม่เคยรับชมเลย"""
    data = []

    # ส่วนที่ 1
    data.append((Q1_ENTRY, random.choice(Q1_OPTIONS)))
    data.append((Q2_ENTRY, random.choice(Q2_OPTIONS)))
    data.append((Q3_ENTRY, random.choice(Q3_OPTIONS)))
    data.append((Q4_ENTRY, random.choice(Q4_OPTIONS)))

    # Q5
    data.append((Q5_ENTRY, Q5_OPTIONS[2]))

    # Q6: สาเหตุไม่เคยรับชม
    for val in random_pick(Q6_OPTIONS, 3):
        data.append((Q6_ENTRY, val))

    data.append(("pageHistory", "0,1,2"))
    return data


def submit_form(data, attempt_num):
    """ส่งแบบฟอร์ม"""
    # เพิ่ม hidden fields
    data.append(("fvv", "1"))
    data.append(("partialResponse", "[null,null,null]"))
    data.append(("fbzx", str(random.randint(1000000000000000000, 9999999999999999999))))

    headers = {
        "Content-Type": "application/x-www-form-urlencoded",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        "Referer": "https://docs.google.com/forms/d/e/1FAIpQLSf68V1hVub88UA2xiwJT5QQ7cHawZlfl2QPHnPsDRcewcoRcQ/viewform",
        "Origin": "https://docs.google.com",
    }

    try:
        response = requests.post(FORM_URL, data=data, headers=headers, timeout=30)
        if response.status_code == 200:
            print(f"  [#{attempt_num}] ✅ ส่งสำเร็จ (HTTP {response.status_code})")
            return True
        else:
            print(f"  [#{attempt_num}] ❌ ล้มเหลว (HTTP {response.status_code})")
            return False
    except requests.RequestException as e:
        print(f"  [#{attempt_num}] ❌ Error: {e}")
        return False


def main():
    print("=" * 60)
    print("  ระบบกรอก Google Form อัตโนมัติ")
    print("  แบบสอบถามมินิซีรีส์จีน (Micro-drama)")
    print("=" * 60)
    print()

    # กำหนดจำนวนครั้งที่ต้องการส่ง
    try:
        count = int(input("จำนวนครั้งที่ต้องการส่ง (default=1): ").strip() or "1")
    except ValueError:
        count = 1

    if count < 1:
        count = 1

    # เลือก Branch
    print()
    print("เลือกเส้นทางคำตอบ:")
    print("  1 = เคยรับชม และปัจจุบันยังคงรับชมอยู่ (ตอบครบทุกข้อ)")
    print("  2 = เคยรับชมในอดีต แต่ปัจจุบันไม่ได้รับชมแล้ว")
    print("  3 = ไม่เคยรับชมเลย")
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
            branch_name = "A (รับชมอยู่)"
        elif branch_choice == 2:
            data = build_branch_b_data()
            branch_name = "B (เลิกรับชม)"
        elif branch_choice == 3:
            data = build_branch_c_data()
            branch_name = "C (ไม่เคยรับชม)"
        else:
            r = random.choices([1, 2, 3], weights=[60, 25, 15])[0]
            if r == 1:
                data = build_branch_a_data()
                branch_name = "A (รับชมอยู่)"
            elif r == 2:
                data = build_branch_b_data()
                branch_name = "B (เลิกรับชม)"
            else:
                data = build_branch_c_data()
                branch_name = "C (ไม่เคยรับชม)"

        print(f"  [{i}/{count}] Branch {branch_name}")

        if submit_form(data, i):
            success_count += 1
        else:
            fail_count += 1

        # หน่วงเวลาระหว่างการส่ง
        if i < count:
            delay = random.uniform(1.0, 3.0)
            time.sleep(delay)

    print("-" * 40)
    print(f"สรุป: สำเร็จ {success_count}/{count} | ล้มเหลว {fail_count}/{count}")
    print()


if __name__ == "__main__":
    main()
