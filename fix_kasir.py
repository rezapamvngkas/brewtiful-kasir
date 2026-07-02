content = open('index.html').read()

old_func = 'async function approveOrder(id, trxId, chatId, payMethod, total, items, tableId, discount, promoCode) {'
new_func = '''async function approveOrder(id, trxId, chatId, payMethod, total, items, tableId, discount, promoCode) {
  const { data: settingsData } = await db.from('settings').select('*');
  const s = {};
  if (settingsData) settingsData.forEach(r => s[r.key] = r.value);'''

content = content.replace(old_func, new_func)

old_nota = "const nota = `\\`\\`\\`\\n┌──────────────────────────────┐\\n      ☕ BREWTIFUL DAYS        \\n      @BrewtifulDaysBot        \\n└──────────────────────────────┘\\n📋 ${trxId}\\n🕐 ${new Date().toLocaleString('id-ID')}\\n──────────────────────────────\\n💳 Pembayaran : ${payMethod||'Cash'}\\n✅ LUNAS\\n──────────────────────────────\\nTOTAL   Rp ${Number(total).toLocaleString('id-ID')}\\n──────────────────────────────\\n📶 Free WiFi\\n   Password: BrewtifulDays123\\n\\n     Terima kasih! 🙏\\n\\`\\`\\`\\`;"

new_nota = """const discountLine = discount > 0 ? `\\nPotongan Promo : -Rp ${Number(discount).toLocaleString('id-ID')}` : '';
  const subtotal = Number(total) + Number(discount||0);
  const nota = `\\`\\`\\`\\nInvoice\\n================================\\n        ${s.shop_name||'Cafe'}\\n     ${s.shop_ig||''}\\n  ${s.shop_address||''}\\n  WA: ${s.shop_wa||''}\\n================================\\nNo    : ${trxId}\\nMeja  : ${tableId}\\nWaktu : ${new Date().toLocaleTimeString('id-ID')}\\n--------------------------------\\nSubtotal       : Rp ${subtotal.toLocaleString('id-ID')}${discountLine}\\nTotal          : Rp ${Number(total).toLocaleString('id-ID')}\\n Pembayaran  : ${payMethod||'Cash'} LUNAS\\n================================\\n  Free WiFi : ${s.wifi_pass||''}\\n\\n${s.footer_note||'Terima kasih!'}\\n================================\\`\\`\\`\\`;"""

content = content.replace(old_nota, new_nota)

open('index.html', 'w').write(content)
print('Done')
