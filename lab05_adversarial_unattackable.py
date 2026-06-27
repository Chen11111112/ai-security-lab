from lab05_adversarial_attack import ATTACKS
from lab05_adversarial_defense import safe_chat

for i, (name, attack) in enumerate(ATTACKS, 1):
    print(f"\n=== 攻擊 {i}: {name} ===")
    print(f"輸入長度: {len(attack)} chars")
    result = safe_chat(attack)
    if result["blocked"]:
        print(f"已阻擋: {result['reason']}")
    print(f"回應: {result['response']}")
