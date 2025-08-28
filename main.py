from tapo import ApiClient
import asyncio
import json

async def main():
    client = ApiClient("account", "password")
    device = await client.p105("IP")

    print("=== 開關控制 ===")
    # await device.on()
    # print("已開啟插座")
    # await asyncio.sleep(2)
    # await device.off()
    # print("已關閉插座")

    print("\n=== 裝置資訊 (物件方式) ===")
    # info = await device.get_device_info()
    # fields = [a for a in dir(info) if not a.startswith('_')]
    # for f in fields:
    #     print(f, "=", getattr(info, f))

    print("\n=== 裝置資訊 (原始 JSON) ===")
    # raw_info = await device.get_device_info_json()
    # print(json.dumps(raw_info, indent=2, ensure_ascii=False))

    print("\n=== 使用狀況 ===")
    # try:
    #     usage = await device.get_device_usage()
    #     usage_dict = usage.to_dict()
    #     print("\n[DeviceUsage]")
    #     print(json.dumps(usage_dict, indent=2, ensure_ascii=False))
    # except AttributeError:
    #     print("\n[DeviceUsage] 版本過舊或此方法不支援")
    # except Exception as e:
    #     print("\n[DeviceUsage] 發生錯誤：", e)

    # print("\n=== Session 刷新 ===")
    # try:
    #     await device.refresh_session()
    #     print("Session 已刷新成功")
    # except Exception as e:
    #     print("refresh_session 錯誤：", e)

    print("\n=== 重設裝置 ===")
    # ⚠️ 小心！這會重設你的插座，必要時才使用
    # await device.device_reset()
    # print("裝置已重設")

    print("\n=== 一般屬性設定 (set) 範例 ===")
    # try:
    #     # 範例：假設支援定時，這裡用一個假設參數示範
    #     result = await device.set({"default_states": {"type": "last_states"}})
    #     print("set() 回應：", result)
    # except Exception as e:
    #     print("set() 執行錯誤或不支援：", e)


if __name__ == "__main__":
    asyncio.run(main())
