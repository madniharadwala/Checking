import requests

cookies = {
    'NAC': 'gT96Bwgae2UnA',
    'NACT': '1',
    'NNB': 'WLL73H4663IGQ',
    'SRT30': '1758525086',
    '_fwb': '69zViRs6XqAp107ELo2ZSw.1758525690767',
    'SRT5': '1758525725',
}

headers = {
    'accept': 'application/json, text/plain, */*',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'no-cache',
    'content-type': 'application/json',
    'pragma': 'no-cache',
    'priority': 'u=1, i',
    'referer': 'https://smartstore.naver.com/sj_nara/products/4251819454?nl-ts-pid=jKJAxdqVJLhssbCzNLZssssstaN-260650',
    'sec-ch-ua': '"Chromium";v="140", "Not=A?Brand";v="24", "Google Chrome";v="140"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
    'x-client-version': '20250917195224',
    # 'cookie': 'NAC=gT96Bwgae2UnA; NACT=1; NNB=WLL73H4663IGQ; SRT30=1758525086; _fwb=69zViRs6XqAp107ELo2ZSw.1758525690767; SRT5=1758525725',
}

params = {
    'withWindow': 'false',
}

# proxy_unblock_ = {
#     "http": "brd-customer-hl_4fc8c816-zone-web_unlocker_xb905:dxrf7nizvapf@brd.superproxy.io:22225",
#     "https": "brd-customer-hl_4fc8c816-zone-web_unlocker_xb905:dxrf7nizvapf@brd.superproxy.io:22225"
# }
proxy_unblock_ = {
    "http": "brd-customer-hl_87625cf5-zone-freemium:qsclmnsra6bv@brd.superproxy.io:33335",
    "https": "brd-customer-hl_87625cf5-zone-freemium:qsclmnsra6bv@brd.superproxy.io:33335"
}
import sys
sys.path.insert(0, r'D:\Tracetunnel\request_engine-0.0.0-cp313-cp313-win_amd64\Xbyte_Common_Scrape')
# import pyd file name
import request_engine

response = requests.get(
    'https://smartstore.naver.com/i/v2/channels/2sWDxaKauRP11iRxhFDOW/products/4251819454',
    params=params,
    cookies=cookies,
    headers=headers,
    proxies=proxy_unblock_,
    verify=False
)

# args = {
#     "url": 'https://smartstore.naver.com/i/v2/channels/2sWDxaKauRP11iRxhFDOW/products/4251819454',
#     "headers": headers,  # Provide yours if any
#     "request_type": "GET",  # Method should be define get and post
#     "proxy": 'scrape-do',  # Provide proxy in this formats - - -
#     "payload": None,  # Provide yours if any
#     "proxy_region": 'AE',  # Provide yours while using country code if not then Keep it None
#     "projectid": "3147",  # from glacier
#     "feedid": "13063",  # from glacier
#     "cookies": cookies,
#     "custom": "True"
#     # "forward_headers": True,
#     # "server_requests": True,
# }
#
# response = request_engine.make_xbt_request(**args)

print(response.text)
print(response.status_code)

'https://smartstore.naver.com/sj_nara/products/4251819454?nl-ts-pid=jKJAxdqVJLhssbCzNLZssssstaN-260650&NaPm=ct%3Dmfsjdpqi%7Cci%3DER6351aeb2%2D9646%2D11f0%2Db056%2D4e1cb6120fe7%7Ctr%3Dpla%7Chk%3D17aa75bf3a5e9a9240877feaa1f6a745677d33e8%7Cnacn%3D1Kt1BwQpTbc4'
