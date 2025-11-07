import requests, time, randomname, random, re
from urllib.parse import urlencode
import os
import shutil
from colorama import Fore
import msvcrt

stats = {"sent": 0, "fail": 0}

def api():
    sess = requests.Session()
    sess.headers.update({
        "User-Agent": "Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Mobile Safari/537.36",
        "Referer": "https://merokanal.hu/palyazat2025/szavazas/sz1/",
        "Origin": "https://merokanal.hu",
        "X-Requested-With": "XMLHttpRequest"
    })
    form_page = "https://merokanal.hu/palyazat2025/szavazas/sz1/"
    r_get = sess.get(form_page)
    nonce = re.search(r'name="_fluentform_8_fluentformnonce"\s+value="([^"]+)"', r_get.text).group(1)
    inner_data = {
        "__fluent_form_embded_post_id": "11317",
        "_fluentform_8_fluentformnonce": nonce,
        "_wp_http_referer": "/palyazat2025/szavazas/sz1/",
        "dropdown_6": "Kádisev-Varga Zsuzsanna",
        "email": f"{randomname.get_name()}{random.randint(1,5000)}@gmail.com",
        "terms-n-condition": "on"
    }
    encoded_inner = urlencode(inner_data)
    data = {"data": encoded_inner, "action": "fluentform_submit", "form_id": "8"}
    params = {"t": str(int(time.time() * 1000))}
    post_url = "https://merokanal.hu/wp-admin/admin-ajax.php"
    r = sess.post(post_url, params=params, data=data)
    if '"success":true' in r.text:
        stats["sent"] += 1
    else:
        stats["fail"] += 1

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def center_text(text):
    columns = shutil.get_terminal_size().columns
    return "\n".join(line.center(columns) for line in text.splitlines())

def logo():
    logo_text = """
                               _                    _ 
                              | |                  (_)
 _______ _   _ _______  __ _  | |__   __ _  ___ ___ _ 
|_  / __| | | |_  / __|/ _` | | '_ \ / _` |/ __/ __| |
 / /\__ \ |_| |/ /\__ \ (_| | | |_) | (_| | (__\__ \ |
/___|___/\__,_/___|___/\__,_| |_.__/ \__,_|\___|___/_|
                                                      
                                                      
    """
    print(Fore.CYAN + center_text(logo_text))

def start_voting():
    clear()
    logo()
    print(center_text("Press 0 and Enter at any time to stop\n"))
    counter = 0
    while True:
        if msvcrt.kbhit():
            key = msvcrt.getwch()
            if key == "0":
                print(center_text("\nStopped by user."))
                break
        api()
        counter += 1
        clear()
        logo()
        stats_text = f"Sent: {stats['sent']}  Fail: {stats['fail']}"
        print(center_text(stats_text))

        if counter % 5 == 0:
            print(center_text("\nWaiting 15 seconds..."))
            time.sleep(15)
        else:
            time.sleep(0.5) 


def complied():
    while True:
        clear()
        logo()
        print(center_text("[1] Start Voting"))
        print(center_text("[2] Exit Program"))
        print()
        try:
            questn = int(input(": "))
            if questn == 1:
                start_voting()
            elif questn == 2:
                exit(0)
        except ValueError:
            continue

complied()
