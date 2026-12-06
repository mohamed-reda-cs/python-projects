# ==========================================
# Caesar Cipher Encryption Program
# ==========================================

def encrypt(txt, key):
    """
    دالة لتشفير النص باستخدام خوارزمية قيصر (Caesar Cipher)
    بتقوم بإزاحة كل حرف بمقدار محدد (key)
    """
    result = ""
    
    # المرور على كل حرف في النص المدخل
    for char in txt:
        # لو الحرف كبير (Uppercase)
        if char.isupper():
            # تحويل الحرف لـ ASCII، إضافة المفتاح، وضمان إنه يفضل داخل حدود حروف الأبجدية (26 حرف)
            result += chr((ord(char) - ord('A') + key) % 26 + ord('A'))
        
        # لو الحرف صغیر (Lowercase)
        elif char.islower():
            # نفس الفكرة ولكن لحروف الأبجدية الصغيرة
            result += chr((ord(char) - ord('a') + key) % 26 + ord('a'))
        
        # لو الحرف مسافة أو رمز مش حرف، بينزل زي ما هو من غير تغيير
        else:
            result += char
            
    return result

# ------------------------------------------
# Main Program
# ------------------------------------------

# استقبال الرسالة المراد تشفيرها من المستخدم
text = input("Enter your message: ")

# استقبال رقم مفتاح الإزاحة (Key) وتحويله لـ Integer
key = int(input("Enter key (number): "))

# استدعاء الدالة وطباعة النتيجة النهائية
encrypted_text = encrypt(text, key)
print(f"Encrypted: {encrypted_text}")
