lines = open('index.html').readlines()
new_lines = []
for i, line in enumerate(lines):
    if 'BREWTIFUL DAYS' in line and 'const nota' in line:
        new_lines.append("""  const subtotal = Number(total) + Number(discount||0);
  const nota = `\`\`\`\\nInvoice\\n================================\\n        ${s.shop_name||'Cafe'}\\n     ${s.shop_ig||''}\\n  ${s.shop_address||''}\\n  WA: ${s.shop_wa||''}\\n================================\\nNo    : ${trxId}\\nMeja  : ${tableId}\\nWaktu : ${new Date().toLocaleTimeString('id-ID')}\\n--------------------------------\\nSubtotal       : Rp ${subtotal.toLocaleString('id-ID')}${discountLine}\\nTotal          : Rp ${Number(total).toLocaleString('id-ID')}\\n Pembayaran  : ${payMethod||'Cash'} LUNAS\\n================================\\n  Free WiFi : ${s.wifi_pass||''}\\n\\n${s.footer_note||'Terima kasih!'}\\n================================\`\`\``;
""")
    else:
        new_lines.append(line)
open('index.html', 'w').writelines(new_lines)
print('Done')
