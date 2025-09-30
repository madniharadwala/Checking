import requests

cookies = {
    'wcs_bt': 's_243544ba86e93:1758525718',
    'NAC': 'gT96Bwgae2UnA',
    'NACT': '1',
    'NNB': 'WLL73H4663IGQ',
    'SRT30': '1758525086',
    'X-Wtm-Cpt-Tk': 'b5ipGNeHBCljUMF-dLzDrpGz0rNznNXyX0VnaFW2XbnULT9NvNMKpVuTiK2qRKUyR86AYN65olmAhdEFMZFMaEUISh-KRwRqUQqwSbvKqpoRzFnrXWkN0melbqFIsdhSgMcguebtlEb5Z-rKzulm_lPhFErQeoAnbxr5Q1xCyVNZ94CII-euwSB6fjc44bGkifZX5NlMtPG5cF5gS0kTXTPWj2XWSV0QhdCa_mOrqpejvSpHb113Od6wE3dXJ5MyuN7kbhmULz3XzJ_OsQSHc09BHj5CZVq8VN8P4mk1BPJGqov27Cko1suPyFyzW0QqcL58xRNYrE2b98Z_VRMrVZIocKL8Dh3yotO7alfC2SMeIznNj-jRq-zifmpkeOw=',
    '_fwb': '69zViRs6XqAp107ELo2ZSw.1758525690767',
    'SRT5': '1758525725',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'no-cache',
    'pragma': 'no-cache',
    'priority': 'u=0, i',
    'referer': 'https://smartstore.naver.com/sj_nara/products/4251819454?nl-ts-pid=jKJAxdqVJLhssbCzNLZssssstaN-260650&NaPm=ct%3Dmfsjdpqi%7Cci%3DER6351aeb2%2D9646%2D11f0%2Db056%2D4e1cb6120fe7%7Ctr%3Dpla%7Chk%3D17aa75bf3a5e9a9240877feaa1f6a745677d33e8%7Cnacn%3D1Kt1BwQpTbc4',
    'sec-ch-ua': '"Chromium";v="140", "Not=A?Brand";v="24", "Google Chrome";v="140"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
    # 'cookie': 'wcs_bt=s_243544ba86e93:1758525718; NAC=gT96Bwgae2UnA; NACT=1; NNB=WLL73H4663IGQ; SRT30=1758525086; X-Wtm-Cpt-Tk=b5ipGNeHBCljUMF-dLzDrpGz0rNznNXyX0VnaFW2XbnULT9NvNMKpVuTiK2qRKUyR86AYN65olmAhdEFMZFMaEUISh-KRwRqUQqwSbvKqpoRzFnrXWkN0melbqFIsdhSgMcguebtlEb5Z-rKzulm_lPhFErQeoAnbxr5Q1xCyVNZ94CII-euwSB6fjc44bGkifZX5NlMtPG5cF5gS0kTXTPWj2XWSV0QhdCa_mOrqpejvSpHb113Od6wE3dXJ5MyuN7kbhmULz3XzJ_OsQSHc09BHj5CZVq8VN8P4mk1BPJGqov27Cko1suPyFyzW0QqcL58xRNYrE2b98Z_VRMrVZIocKL8Dh3yotO7alfC2SMeIznNj-jRq-zifmpkeOw=; _fwb=69zViRs6XqAp107ELo2ZSw.1758525690767; SRT5=1758525725',
}

params = {
    'nl-ts-pid': 'jKJAxdqVJLhssbCzNLZssssstaN-260650',
}

response = requests.get(
    'https://smartstore.naver.com/sj_nara/products/4251819454',
    params=params,
    cookies=cookies,
    headers=headers,
)

print(response.text)
print(response.status_code)

'https://smartstore.naver.com/sj_nara/products/4251819454?nl-ts-pid=jKJAxdqVJLhssbCzNLZssssstaN-260650&NaPm=ct%3Dmfsjdpqi%7Cci%3DER6351aeb2%2D9646%2D11f0%2Db056%2D4e1cb6120fe7%7Ctr%3Dpla%7Chk%3D17aa75bf3a5e9a9240877feaa1f6a745677d33e8%7Cnacn%3D1Kt1BwQpTbc4'