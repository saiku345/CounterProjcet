from pyscript import document, when  

class Counter:
    """คลาสตัวนับ มี Attribute 3 ตัว และ Method 4 ตัว"""

    
    def __init__(self, name, value=0, step=1):
        self.name = name   
        self.value = value 
        self.step = step   

  

    def increment(self):
        """เพิ่มค่าตาม step แล้ว return ค่าใหม่"""
        self.value += self.step
        return self.value

    def decrement(self):
        """ลดค่าตาม step แล้ว return ค่าใหม่"""
        self.value -= self.step
        return self.value

    def reset(self):
        """ตั้งค่าเป็น 0 แล้ว return ค่าใหม่"""
        self.value = 0
        return self.value

    def get_display(self):
        """คืนข้อความสำหรับแสดงบนจอ (รวม name + value)"""
        return f"{self.name}: {self.value}"



counter = Counter(name="ค่าปัจจุบัน", value=0, step=1)


def update_screen():
    doc_display = document.getElementById("display")
    doc_label = document.getElementById("label")
    if doc_display:
        doc_display.innerText = str(counter.value)
    if doc_label:
        doc_label.innerText = counter.get_display()


@when("click", "#btn_plus")
def on_plus(event):
    counter.increment()
    update_screen()


@when("click", "#btn_minus")
def on_minus(event):
    counter.decrement()
    update_screen()


@when("click", "#btn_reset")
def on_reset(event):
    counter.reset()
    update_screen()
