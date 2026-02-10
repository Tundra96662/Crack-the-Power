m = 2756326214127165272055984685514956804647775230871038407549

m_bytes = m.to_bytes((m.bit_length() + 7) // 8, 'big')
print(m_bytes)              # raw bytes

print(m_bytes.decode())     # try UTF-8 / ASCII directly