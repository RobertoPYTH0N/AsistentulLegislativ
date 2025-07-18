for t in termeni_data['termeni']:
    termen = re.escape(t['termen'])
    explicatie = t['explicatie']
    pattern = re.compile(rf'\b({termen})\b', re.IGNORECASE)
    replacement = rf'<span class="highlighted-term" title="{explicatie}">\1</span>'
    continut_original = pattern.sub(replacement, continut_original)

    # Test optional: afișează ce termen a fost găsit
    if re.search(pattern, lege.continut):
        print("Termen găsit:", t['termen'])
        replacement = rf'<span class="highlighted-term" title="{explicatie}">\1</span>'
        continut_original = pattern.sub(replacement, continut_original)