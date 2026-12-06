-- Keep every Markdown table within the printable page width.
-- This filter changes only LaTeX column widths, never table text or structure.
function Table(tbl)
  local n = #tbl.colspecs
  if n == 0 then
    return tbl
  end

  local weights = {}
  local total = 0
  for i, spec in ipairs(tbl.colspecs) do
    local w = spec[2] or 0
    if w <= 0 then w = 1 end
    weights[i] = w
    total = total + w
  end

  -- Reserve a small margin for inter-column padding and vertical rules.
  local usable = 0.96
  for i, spec in ipairs(tbl.colspecs) do
    spec[2] = usable * weights[i] / total
  end
  return tbl
end
