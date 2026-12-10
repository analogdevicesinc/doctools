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

local function inline_image(inline)
  if inline.t == "Image" then
    return inline
  end
  if inline.t == "Link" and #inline.content == 1 and inline.content[1].t == "Image" then
    return inline.content[1]
  end
end

local function wrap_images(inlines)
  for i = #inlines, 2, -1 do
    if inline_image(inlines[i]) then
      -- Stretch the preceding line only if TeX takes the break.
      inlines:insert(i, pandoc.RawInline("latex", "\\hfil\\penalty0\\hfilneg{}"))
    end
  end
  return inlines
end

-- Reserve room for a step and its screenshot to stay on the same page.
local function image_height(block)
  if not block or (block.t ~= "Para" and block.t ~= "Plain" and block.t ~= "Figure") then
    return nil
  end
  local height
  local function from(img)
    height = height or tonumber(img.attributes["height-in"] or img.attributes["data-height-in"])
  end
  if block.t == "Figure" then
    block:walk({ Image = from })
    return height
  end
  local has_text = false
  for _, inline in ipairs(block.content) do
    local img = inline_image(inline)
    if img then
      from(img)
    elseif inline.t ~= "Space" and inline.t ~= "SoftBreak" and inline.t ~= "LineBreak" then
      has_text = true
    end
  end
  return height, has_text
end

local function keep_text_with_image(blocks)
  for i, block in ipairs(blocks) do
    local h, has_text = image_height(block)
    local next_h, next_has_text = image_height(blocks[i + 1])
    if not h and has_text and not next_has_text then
      h = next_h
    elseif not has_text or (h and h < 0.5) then
      h = nil
    end
    if h then
      -- A raw block adds a paragraph break that can detach a pending list label.
      block.content:insert(1, pandoc.RawInline("latex", string.format(
        "\\Needspace*{\\dimexpr %.2fin+3\\baselineskip\\relax}", math.min(h, 8.5))))
    end
  end
  return blocks
end

function Pandoc(doc)
  if not FORMAT:match("latex") then
    return doc
  end
  doc = doc:walk({ Blocks = keep_text_with_image })
  doc = doc:walk({
    traverse = "topdown",
    Header = function(h) return h, false end,
    Code = breakable_code,
    Inlines = wrap_images,
  })
  doc.blocks:insert(1, pandoc.RawBlock("latex", "\\clearpage\\pagenumbering{arabic}"))
  return doc
end
