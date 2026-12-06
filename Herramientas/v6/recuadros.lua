-- Recuadros con etiqueta y portada para los documentos V6.
local nombres = { metodo = "Método", docente = "Aporte docente", libro = "Aporte bibliográfico",
  ojo = "Ojo", consigna = "Consigna", solucion = "Solución", clave = "Idea clave" }

function Div(d)
  for _, c in ipairs(d.classes) do
    if nombres[c] then
      local texto = d.attributes["etiqueta"] or nombres[c]
      d.attributes["etiqueta"] = nil
      table.insert(d.content, 1, pandoc.Plain({ pandoc.Span(pandoc.Str(texto), { class = "etiqueta" }) }))
      return d
    end
  end
end

function Pandoc(doc)
  if not FORMAT:match("html") or FORMAT:match("epub") then return doc end
  local m = doc.meta
  local s = pandoc.utils.stringify
  local html = '<section class="portada"><div class="curso">Arquitectura de Computadoras · Facultad de Ingeniería · UdelaR</div>' ..
    '<div class="numero">' .. s(m.numero or "") .. '</div>' ..
    '<div class="titulo">' .. s(m.title or "") .. '</div>' ..
    '<div class="subtitulo">' .. s(m.subtitle or "") .. '</div>' ..
    '<div class="pie">' .. s(m.ficha or "") .. '</div></section>'
  doc.meta["include-before"] = pandoc.MetaBlocks({ pandoc.RawBlock("html", html) })
  return doc
end
