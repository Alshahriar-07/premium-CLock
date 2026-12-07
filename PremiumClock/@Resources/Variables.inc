;===============================================================
;  PREMIUM DIGITAL CLOCK - user variables
;===============================================================

[Variables]

; --- Scale ------------------------------------------------
; 1.00 = 100%. Mouse wheel over the clock changes this by
; 0.05 per step between 0.50 and 2.00 and saves it back here.
Scale=1.00

; --- Layout (100% values, everything is multiplied by Scale) ---
; Digit cell heights are all equal so the baselines line up.
CellH=216

; Base width the two rows are centred in (the widest possible row).
BaseW=375

; Vertical offset of the minutes row. 200 puts a 2-9 px optical
; gap between the rows depending on the glyph tops.
RowY=202

; Total skin size at 100%.
SkinW=375
SkinH=418

; Set automatically to 1 after the first launch so the clock
; stays where you drag it. Delete the line (or set it to 0) to
; have it re-centre itself on the next load.
Placed=0
