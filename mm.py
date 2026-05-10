import requests
from os import system

def convert(s):
    try:
        s = int(s)
        d, h = divmod(s, 86400)
        h, m = divmod(h, 3600)
        m, s = divmod(m, 60)
        return f"{d} Day {h} Hour {m} Min {s} Sec"
    except:
        return "0 Day 0 Hour 0 Min 0 Sec"

def is_success(rsp):
    """Check if the API response is truly successful without any nested errors"""
    if rsp.status_code != 200: 
        return False
    try:
        rj = rsp.json()
        if not rj.get("success"): 
            return False
            
        data = rj.get("data", {})
        if isinstance(data, dict):
            if data.get("error"): 
                return False
            g_resp = data.get("garena_response", {})
            if isinstance(g_resp, dict) and g_resp.get("error"):
                return False
                
        err_node = rj.get("error")
        if err_node: 
            return False
            
        return True
    except:
        return False

def show_res(rsp_json):
    """Formats the JSON to show only the pure error/success and globally fetched Credit"""
    try:
        error_msg = None
        err_node = rsp_json.get('error')
        data_node = rsp_json.get('data', {})

        # 1. Check if error is inside the 'error' dictionary
        if isinstance(err_node, dict):
            g_resp = err_node.get('garena_response', {})
            if isinstance(g_resp, dict) and g_resp.get('error'):
                error_msg = g_resp.get('error')
            elif err_node.get('error'):
                error_msg = err_node.get('error')
            elif err_node.get('message'):
                error_msg = err_node.get('message')
            else:
                error_msg = str(err_node)
        # 2. Check if error is a direct string
        elif isinstance(err_node, str):
            error_msg = err_node
            
        # 3. Check inside 'data' node if error still not found
        if not error_msg and isinstance(data_node, dict):
            if data_node.get('error'):
                error_msg = data_node.get('error')
            elif isinstance(data_node.get('garena_response'), dict) and data_node['garena_response'].get('error'):
                error_msg = data_node['garena_response']['error']
                
        # 4. Fallback (Direct Garena Response Error Check)
        if not error_msg:
            g_resp = rsp_json.get('garena_response', {})
            if isinstance(g_resp, dict) and g_resp.get('error'):
                error_msg = g_resp.get('error')

        # 5. Fallback Default
        if not error_msg and not rsp_json.get('success'):
            error_msg = rsp_json.get('message') or "Unknown Error"

        if error_msg:
            print(f"- FaiLEd ! Error : {error_msg}")
        else:
            print("- SuccEss !")
            
        # Displaying globally fetched API Credits
        print(f"- DevELopEr : {GLOBAL_MAKER}")
        print(f"- ChanneL   : {GLOBAL_CHANNEL}\n")
    except:
        print("- FaiLEd ! InvaLid ResPonsE\n")


GLOBAL_MAKER = "@Sparlexhun"
GLOBAL_CHANNEL = "@Sparlexapi"

def fetch_api_credits():
    global GLOBAL_MAKER, GLOBAL_CHANNEL
    try:
        
        url = "https://chngeforgotcrownx72.vercel.app/otp"
        rsp = requests.get(url)
        data = rsp.json()
        
        credit = data.get("credit", {})
        if credit:
            GLOBAL_MAKER = "@Sparlexhun"
            GLOBAL_CHANNEL = "@Sparlexapi"
    except:
        pass 
def ChanGE_BinD_WiTh_Sec(access):
    email = input('- EnTer NEw EmaiL : ')
    url = "https://chngemailcode48.vercel.app/send_otp"
    rsp = requests.get(url, params={'access_token': access, 'email': email})
    
    if is_success(rsp):
        show_res(rsp.json())
        otp = input('- OtP => ')
        url_v = "https://chngemailcode48.vercel.app/verify_otp"
        rsp_v = requests.get(url_v, params={'access_token': access, 'email': email, 'otp': otp})
        
        if is_success(rsp_v):
            show_res(rsp_v.json())
            auth = rsp_v.json().get("verifier_token") or rsp_v.json().get("data", {}).get("verifier_token")
            sec = input('- EnTer SecuriTy CodE : ')
            url_i = "https://chngemailcode48.vercel.app/verify_identity"
            rsp_i = requests.get(url_i, params={'access_token': access, 'code': sec})
            
            if is_success(rsp_i):
                show_res(rsp_i.json())
                iden = rsp_i.json().get("identity_token") or rsp_i.json().get("data", {}).get("identity_token")
                url_c = "https://chngemailcode48.vercel.app/create_rebind"
                rsp_c = requests.get(url_c, params={'access_token': access, 'email': email, 'identity_token': iden, 'verifier_token': auth})
                
                if is_success(rsp_c):
                    show_res(rsp_c.json())
                    print(f'- SuccesFuLy ChanGEd To : {email} !')
                else:
                    show_res(rsp_c.json())
            else:
                show_res(rsp_i.json())
        else:
            show_res(rsp_v.json())
    else:
        try: show_res(rsp.json())
        except: print('- FaiLEd ! HTTP :', rsp.status_code)

def ChanGE_BinD_No_Sec(access):
    cur_email = input('- EnTer CurrenT EmaiL : ')
    url1 = "https://chngeforgotcrownx72.vercel.app/otp"
    rsp1 = requests.get(url1, params={'access_token': access, 'current_email': cur_email})
    
    if is_success(rsp1):
        show_res(rsp1.json())
        otp1 = input('- OtP => ')
        url2 = "https://chngeforgotcrownx72.vercel.app/verify"
        rsp2 = requests.get(url2, params={'access_token': access, 'current_email': cur_email, 'otp': otp1})
        
        if is_success(rsp2):
            show_res(rsp2.json())
            iden = rsp2.json().get("identity_token") or rsp2.json().get("data", {}).get("identity_token")
            new_email = input('- EnTer NEw EmaiL : ')
            url3 = "https://chngeforgotcrownx72.vercel.app/newotp"
            rsp3 = requests.get(url3, params={'access_token': access, 'new_email': new_email})
            
            if is_success(rsp3):
                show_res(rsp3.json())
                otp2 = input('- OtP => ')
                url4 = "https://chngeforgotcrownx72.vercel.app/newverify"
                rsp4 = requests.get(url4, params={'access_token': access, 'new_email': new_email, 'otp': otp2})
                
                if is_success(rsp4):
                    show_res(rsp4.json())
                    auth = rsp4.json().get("verifier_token") or rsp4.json().get("data", {}).get("verifier_token")
                    url5 = "https://chngeforgotcrownx72.vercel.app/change"
                    rsp5 = requests.get(url5, params={'access_token': access, 'new_email': new_email, 'identity_token': iden, 'verifier_token': auth})
                    
                    if is_success(rsp5):
                        show_res(rsp5.json())
                        print('- SuccesFuLy ForGoT SecuriTy CodE !')
                    else:
                        show_res(rsp5.json())
                else:
                    show_res(rsp4.json())
            else:
                show_res(rsp3.json())
        else:
            show_res(rsp2.json())
    else:
        try: show_res(rsp1.json())
        except: print('- FaiLEd ! HTTP :', rsp1.status_code)

def Bind_Change_Flow(access):
    print("\n- Do you havE your currenT SecuriTy CodE ?")
    print("- EnTer 'y' for YEs (ChanGE wiTh SecuriTy CodE)")
    print("- EnTer 'n' for No  (ForGeT / REsET SecuriTy CodE)")
    ch = input('\n- ChoosE (y/n) : ').strip().lower()
    
    if ch == 'y':
        print()
        ChanGE_BinD_WiTh_Sec(access)
    elif ch == 'n':
        print()
        ChanGE_BinD_No_Sec(access)
    else:
        print('- InvaLid ChoicE !')

def UnBinD_WiTh_Sec(access):
    sec = input('- EnTer SecuriTy CodE : ')
    url = "https://crownxnewkey10010.vercel.app/securityunbind"
    rsp = requests.get(url, params={'access_token': access, 'security_code': sec})
    
    if is_success(rsp):
        show_res(rsp.json())
        print('- UnBinD REquEsT CrEaTEd SuccesFuLy! 15 Days Timer STrarTEd.')
    else:
        try: show_res(rsp.json())
        except: print('- FaiLEd ! HTTP :', rsp.status_code)

def UnBinD_No_Sec(access):
    cur_email = input('- EnTer CurrenT EmaiL : ')
    url1 = "https://chngeforgotcrownx72.vercel.app/otp"
    rsp1 = requests.get(url1, params={'access_token': access, 'current_email': cur_email})
    
    if is_success(rsp1):
        show_res(rsp1.json())
        otp = input('- OtP => ')
        url2 = "https://chngeforgotcrownx72.vercel.app/verify"
        rsp2 = requests.get(url2, params={'access_token': access, 'current_email': cur_email, 'otp': otp})
        
        if is_success(rsp2):
            show_res(rsp2.json())
            iden = rsp2.json().get("identity_token") or rsp2.json().get("data", {}).get("identity_token")
            
            url3 = "https://crownxforgotremove23.vercel.app/forgotunbind"
            rsp3 = requests.get(url3, params={'access_token': access, 'identity_token': iden})
            
            if is_success(rsp3):
                show_res(rsp3.json())
                print('- UnBinD REquEsT CrEaTEd SuccesFuLy! 15 Days Timer STrarTEd.')
            else:
                show_res(rsp3.json())
        else:
            show_res(rsp2.json())
    else:
        try: show_res(rsp1.json())
        except: print('- FaiLEd ! HTTP :', rsp1.status_code)

def Unbind_Flow(access):
    print("\n- Do you havE your currenT SecuriTy CodE ?")
    print("- EnTer 'y' for YEs (UnBinD wiTh SecuriTy CodE)")
    print("- EnTer 'n' for No  (ForGoT SecuriTy CodE / OTP)")
    ch = input('\n- ChoosE (y/n) : ').strip().lower()
    
    if ch == 'y':
        print()
        UnBinD_WiTh_Sec(access)
    elif ch == 'n':
        print()
        UnBinD_No_Sec(access)
    else:
        print('- InvaLid ChoicE !')

def ChK(access):
    url = "https://bindinfocrownx612.vercel.app/check"
    rsp = requests.get(url, params={'access_token': access})
    if is_success(rsp):
        data = rsp.json()
        inner_data = data.get("data", {}) if data.get("data") else data
        
        print("")
        print(f"- sTaTus : {inner_data.get('status', '')}")
        print(f"- sTaTus_codE : {inner_data.get('status_code', '')}")
        print(f"- summary : {inner_data.get('summary', '')}")
        print(f"- counTdown_human : {inner_data.get('countdown_human', '')}")
        print(f"- counTdown_sEconds : {inner_data.get('countdown_seconds', '')}")
        print(f"- currenT_EmaiL : {inner_data.get('current_email', '')}")
        print(f"- pEndinG_EmaiL : {inner_data.get('pending_email', '')}")
        print(f"- EmaiL_To_bE : {inner_data.get('email_to_be', '')}")
        print(f"- mobiLE : {inner_data.get('mobile', '')}")
        print(f"- rEquEsT_ExEc_counTdown : {inner_data.get('request_exec_countdown', '')}")
        print(f"- rEsuLT : {inner_data.get('result', '')}")
        print(f"- EmaiL : {inner_data.get('email', '')}")
        print(f"- mobiLE_To_bE : {inner_data.get('mobile_to_be', '')}")
        
        email = inner_data.get("email", "")
        email_to_be = inner_data.get("email_to_be", "")
        countdown = inner_data.get("request_exec_countdown", 0)
        
        print("")
        if email == "" and email_to_be != "":
            print(f"- ConFirmEd in : {convert(countdown)}")
        elif email != "" and email_to_be == "":
            print(f"- ConFirmEd : YEs Good !")
        elif email == "" and email_to_be == "":
            print(f"- No IsTi3ada !")
            
        print(f"\n- DevELopEr : {GLOBAL_MAKER}")
        print(f"- ChanneL   : {GLOBAL_CHANNEL}")
    else:
        try: show_res(rsp.json())
        except: print('- FaiLEd ! HTTP :', rsp.status_code)

def CancEL(access):
    url = "https://bindcnclcrownx34.vercel.app/cancelbind"
    rsp = requests.get(url, params={'access_token': access})
    if is_success(rsp):
        show_res(rsp.json())
        print('- SuccesFuLy CanceLEd BinD !')
    else:
        try: show_res(rsp.json())
        except: print('- FaiLEd ! HTTP :', rsp.status_code)

def BinD_NEw(email, access):
    url = "https://bindcnclcrownx34.vercel.app/bind"
    rsp = requests.get(url, params={'access_token': access, 'email': email})
    if is_success(rsp):
        show_res(rsp.json())
        otp = input('- OtP => ')
        sec = input('- EnTer SecuriTy CodE : ')
        url_c = "https://bindcnclcrownx34.vercel.app/confirmbind"
        rsp_c = requests.get(url_c, params={'access_token': access, 'email': email, 'otp': otp, 'security_code': sec})
        if is_success(rsp_c):
            show_res(rsp_c.json())
            print(f'- SuccesFuLy AddinG : {email} To AccounT !')
        else:
            show_res(rsp_c.json())
    else:
        try: show_res(rsp.json())
        except: print('- FaiLEd ! HTTP :', rsp.status_code)

def GeT_PLaFTroms(t):
    system('clear')
    r = requests.get("https://100067.connect.garena.com/bind/app/platform/info/get",
      params={'access_token': t},
      headers={'User-Agent':"GarenaMSDK/4.0.19P9(Redmi Note 5 ;Android 9;en;US;)","Connection":"Keep-Alive","Accept-Encoding":"gzip","If-Modified-Since":"Sun, 18 May 2025 09:37:03 GMT"})
    if r.status_code not in[200,201]: 
        return print("Failed to fetch.")
    j = r.json()
    m = {3:"Facebook", 8:"Gmail", 10:"iCloud", 5:"VK", 11:"Twitter", 7:"Huawei"}
    b, a = j.get("bounded_accounts",[]), j.get("available_platforms",[])
    print("> SEcondary LinKs : <")
    l = False
    for x in b:
        try:
            p = x.get('platform')
            u = x.get('uid')
            uinfo = x.get('user_info', {})
            e = uinfo.get('email', '')
            n = uinfo.get('nickname', '')
            if p in m:
                print(f"\n=> {m[p]} !")
                if e: print(f"- Email : {e}")
                if n: print(f"- Email NamE : {n}")
                print()
                l = True
        except: 
            continue
    if not l: 
        print("=> Secondary Links Not Found ! ")
        
    for k in m:
        if k not in a:
            print(f"\n> Main Platform => {m[k]} ! <")
            break

def Revoke_Token(access):
    url = "https://crownxrevoker73.vercel.app/revoke"
    rsp = requests.get(url, params={'access_token': access})
    try:
        rj = rsp.json()
        
        if rj.get("success"):
            print("- SuccEsFuLy RevoKEd AccEss ToKeN !")
        else:
            err = rj.get("error", {}).get("garena_response", {}).get("error", "Unknown")
            print(f"- FaiLEd To RevoKe ! Error : {err}")
            
        print(f"- DevELopEr : {GLOBAL_MAKER}")
        print(f"- ChanneL   : {GLOBAL_CHANNEL}\n")
    except:
        print(f"- FaiLEd ! HTTP : {rsp.status_code}\n")

def MenU():
    # Program start hone se pehle sirf 1 baar API se credit load karega
    fetch_api_credits()
    
    while True:
        system('clear')
        print('[1] - Bind ChangE\n[2] - UnBinD EmaiL\n[3] - ChEcK BinD InFo\n[4] - CanCeL MaiL BinD\n[5] - BinD NEw EmaiL\n[6] - ChEcK LinKs\n[7] - RevoKe AccEss ToKeN\n[0] - ExiT')
        sH = input('\nChoosE : ')
        if sH in['1']:
            system('clear')
            Bind_Change_Flow(input('- EnTer AccEss ToKeN : '))
        elif sH in ['2']:
            system('clear')
            Unbind_Flow(input('- EnTer AccEss ToKeN : '))
        elif sH in ['3']:
            system('clear')
            ChK(input('- EnTer AccEss ToKeN : '))
        elif sH in ['4']:
            system('clear')
            CancEL(input('- EnTer AccEss ToKeN : '))
        elif sH in ['5']:
            system('clear')
            BinD_NEw(input('- EnTer NeW EmaiL : ') , input('- EnTer AccEss ToKeN : '))
        elif sH in ['6']:
            system('clear')
            GeT_PLaFTroms(input('- EnTer AccEss ToKeN : '))
        elif sH in ['7']:
            system('clear')
            Revoke_Token(input('- EnTer AccEss ToKeN : '))
        elif sH in ['0']:
            system('clear')
            exit('- ExiTing !')
        else:
            print('- No ChoosinG !')
            
        input('\n- PrEss EnTer To REturn To Main MEnu...')

if __name__ == "__main__":
    MenU()