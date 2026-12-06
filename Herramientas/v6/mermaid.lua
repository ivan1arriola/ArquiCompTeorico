-- Reemplaza ```{.mermaid caption="..."} por una figura SVG generada con mermaid_svg.cjs.
-- Los SVG se guardan en la carpeta figuras/ junto al documento (se versionan).
local aqui = PANDOC_SCRIPT_FILE:match("(.*/)")
local n = 0
function CodeBlock(b)
  if not b.classes:includes("mermaid") then return nil end
  n = n + 1
  local nombre = b.identifier ~= "" and b.identifier or ("fig" .. n)
  local dir = "figuras"
  os.execute("mkdir -p " .. dir)
  local mmd = dir .. "/" .. nombre .. ".mmd"
  local f = io.open(mmd, "r")
  local previo = f and f:read("a") or nil
  if f then f:close() end
  local svg = dir .. "/" .. nombre .. ".svg"
  local existe = io.open(svg, "r")
  if existe then existe:close() end
  if previo ~= b.text or not existe then
    local g = io.open(mmd, "w"); g:write(b.text); g:close()
    os.execute("node " .. aqui .. "mermaid_svg.cjs " .. dir .. " " .. mmd)
  end
  local cap = b.attributes["caption"] or ""
  local img = pandoc.Image(pandoc.read(cap, "markdown").blocks[1] and pandoc.utils.blocks_to_inlines(pandoc.read(cap, "markdown").blocks) or {}, svg, "", {id = nombre})
  return pandoc.Figure(pandoc.Plain({img}), {pandoc.Plain(img.caption)}, {id = nombre})
end
