-- Kişisel kitap görsellerini varsa yerel rapora dahil et.
function Div(el)
  if not el.classes:includes("local-book-figure") then return nil end
  local path = el.attributes.path
  if not path then return el.content end
  local f = io.open(path, "rb")
  if not f then return el.content end
  f:close()
  local caption = el.attributes.caption or "Boduroğlu, s. 4, Şekil 1: kutup başına görünür güce bağlı faydalanma katsayısı. Kişisel kitap kopyasından alınmıştır."
  local md = "![" .. caption .. "](" .. path .. "){width=100%}"
  return pandoc.read(md, "markdown").blocks
end
