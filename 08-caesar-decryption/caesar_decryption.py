# ==========================================
# Caesar Cipher Decryption Program
# ==========================================

def decrypt(txt, key):
    """
    دالة لفك تشفير النص المشفّر بخوارزمية قيصر (Caesar Cipher)
    بتعمل نفس منطق التشفير بالظبط، لكن بتطرح المفتاح بدل ما تجمعه
    """
    result = ""

    # المرور على كل حرف في النص المشفّر
    for char in txt:
        # لو الحرف كبير (Uppercase)
        if char.isupper():
            # نرجع الحرف خطوات للخلف، و % 26 بتضمن إنه يلف داخل الأبجدية
            result += chr((ord(char) - ord('A') - key) % 26 + ord('A'))

        # لو الحرف صغير (Lowercase)
        elif char.islower():
            result += chr((ord(char) - ord('a') - key) % 26 + ord('a'))

        # لو الحرف مسافة أو رمز مش حرف، بينزل زي ما هو من غير تغيير
        else:
            result += char

    return result

# ------------------------------------------
# Main Program
# ------------------------------------------

# استقبال الرسالة المشفّرة من المستخدم
message = input("Enter the encrypted message: ")

# استقبال نفس المفتاح اللي اتشفّرت بيه الرسالة
key = int(input("Enter the key: "))

print(f"Decrypted: {decrypt(message, key)}")
