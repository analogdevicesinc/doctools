-- Pandoc Lua filter: turns the admonitions that zensical_to_latex.py normalises
-- (<div class="admonition TYPE" data-title="...">) into the adiadmonition
-- tcolorbox from preamble.tex, and switches to arabic page numbers
-- after the table of contents.

-- Material for MkDocs admonition types -> doctools accent colours
local colour_for = {
  note = "adm-note", abstract = "adm-note", summary = "adm-note", tldr = "adm-note",
  info = "adm-note", todo = "adm-note",
  tip = "adm-tip", hint = "adm-tip", important = "adm-tip",
  success = "adm-tip", check = "adm-tip", done = "adm-tip",
  question = "adm-tip", help = "adm-tip", faq = "adm-tip", seealso = "adm-tip",
  warning = "adm-warning", caution = "adm-warning", attention = "adm-warning",
  failure = "adm-danger", fail = "adm-danger", missing = "adm-danger",
  danger = "adm-danger", error = "adm-danger", bug = "adm-danger",
  example = "adm-todo",
  quote = "adm-quote", cite = "adm-quote",
}

local icon_for = {
  ["adm-note"] = "InfoCircle",
  ["adm-tip"] = "Lightbulb[regular]",
  ["adm-warning"] = "ExclamationTriangle",
  ["adm-danger"] = "TimesCircle",
  ["adm-todo"] = "Flask",
  ["adm-quote"] = "QuoteLeft",
}

local function latex_inline(text)
  local doc = pandoc.Pandoc({ pandoc.Plain(pandoc.Inlines(text)) })
  return (pandoc.write(doc, "latex"):gsub("%s+$", ""))
end

function Div(el)
  if not el.classes:includes("admonition") then
    return nil
  end
  local colour = "adm-note"
  for _, class in ipairs(el.classes) do
    if colour_for[class] then
      colour = colour_for[class]
      break
    end
  end
  local title = el.attributes["title"] or el.attributes["data-title"] or "Note"
  local blocks = pandoc.Blocks({
    pandoc.RawBlock("latex",
      "\\begin{adiadmonition}{" .. colour .. "}{" .. latex_inline(title) .. "}{\\fa" .. icon_for[colour] .. "}"),
  })
  blocks:extend(el.content)
  blocks:insert(pandoc.RawBlock("latex", "\\end{adiadmonition}"))
  return blocks
end

-- Long inline code (paths, package names) may break after / \ _ . so it
-- doesn't run off the page or out of table cells. Headings are skipped so
-- PDF bookmarks stay clean.
local function breakable_code(code)
  if #code.text < 16 then
    return nil
  end
  local tex = pandoc.write(pandoc.Pandoc({ pandoc.Plain({ code }) }), "latex"):gsub("%s+$", "")
  tex = tex:gsub("/", "/\\allowbreak{}")
           :gsub("\\_", "\\_\\allowbreak{}")
           :gsub("\\textbackslash{}", "\\textbackslash{}\\allowbreak{}")
           :gsub("%.", ".\\allowbreak{}")
  return pandoc.RawInline("latex", tex)
end

function Pandoc(doc)
  if not FORMAT:match("latex") then
    return doc
  end
  doc = doc:walk({
    traverse = "topdown",
    Header = function(h) return h, false end,
    Code = breakable_code,
  })
  doc.blocks:insert(1, pandoc.RawBlock("latex", "\\clearpage\\pagenumbering{arabic}"))
  return doc
end
