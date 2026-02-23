import sys

def run_uni(text:str) -> tuple[str, dict[int, int], str]:
    pc = 0
    reg = [0 for _ in range(65536)]
    
    bincode = [ord(i) for i in text]
    if len(bincode) == 0:
        return "", {}, ""
        
    bincode = [0] + bincode
    pos = 1
    res = 0
    output_str = ""
    
    # 実行ループ
    while pos < len(bincode):
        now = bincode[pos] - res
        
        # 改行の処理（ジャンプ命令）
        if text[pos-1] == "\n":
            if reg[pc] != 0:
                pos = now % (len(bincode) - 1)
                # 無限ループ防止のため最小限の安全策（posが0になると死ぬので補正）
                if pos == 0: pos = 1
                continue
        
        # 基本命令の分岐
        if text[pos-1] == "\n":
            pass # 改行自体は何もしない
        elif now > 0:
            reg[pc] = (now + reg[pc]) % 65535
        elif now < 0:
            pc = (-now + reg[pc]) % 65535
        elif now == 0:
            if bincode[pos] % 2 == 0: # 偶数なら Input
                try:
                    user_input = input(f"[Input req at pos {pos}]: ")
                    reg[pc] = ord(user_input[0]) if user_input else 0
                except EOFError:
                    reg[pc] = 0
            else: # 奇数なら Print
                output_str += chr(reg[pc])
        
        res = bincode[pos]
        pos += 1

    # 有効なメモリの抽出
    active_mem = {i: v for i, v in enumerate(reg) if v != 0}
    # メモリ上の文字化
    mem_chars = "".join([chr(v) for v in reg if v != 0])
    
    return output_str, active_mem, mem_chars

# --- 実行セクション ---
if __name__ == "__main__":
    # ここに好きな文章を入れる
    code = """ああ、いい。ここ、ああ、いい。"""
    
    print("--- uni Execution Start ---")
    result_a, memory, memory_text = run_uni(code)
    
    print("\n--- Result ---")
    print(f"出力 (a): {result_a}")
    print(f"メモリ上の地層 (Text): {memory_text}")
    print(f"有効レジスタ (Raw): {memory}")