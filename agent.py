import os
import requests
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
client = genai.Client()

# 1. AJANIN KULLANACAĞI ARACI (TOOL) TANIMLIYORUZ
def internetten_solidity_kodu_getir(url: str) -> str:
    """
    Verilen bir GitHub veya raw URL bağlantısından Solidity akıllı sözleşme kodunu metin olarak çeker.
    """
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.text
        return f"Hata: Kod çekilemedi, durum kodu: {response.status_code}"
    except Exception as e:
        return f"Hata oluştu: {str(e)}"


# 2. ANA AJAN FONKSİYONU
def akilli_web3_ajani(kullanici_istegi):
    talimat = """
    Sen otonom bir Web3 Güvenlik Analistisin. 
    Kullanıcı sana doğrudan kod vermek yerine bir URL linki verebilir.
    Eğer kullanıcı bir link verirse, sana sağlanan 'internetten_solidity_kodu_getir' aracını kullanarak kodu çekmelisin.
    Kodu çektikten sonra güvenlik açıklarını incelemeli ve Toprak'a raporlamalısın.
    """

    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=kullanici_istegi,
        config=types.GenerateContentConfig(
            system_instruction=talimat,
            # Ajana kullanabileceği araçların listesini veriyoruz:
            tools=[internetten_solidity_kodu_getir], 
            temperature=0.2
        )
    )
    
    print("\n=== OTONOM AJAN RAPORU ===")
    print(response.text)
    print("==========================\n")

if __name__ == "__main__":
    # Test için ajana direkt kod vermiyoruz, internetteki hatalı bir sözleşmenin linkini veriyoruz!
    test_linki = "https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/v4.9.0/contracts/utils/math/SafeMath.sol"
    
    istek = f"Kanki şu linkteki kodu benim için internetten çek ve analiz et: {test_linki}"
    akilli_web3_ajani(istek)