from docx import Document
from docx.shared import Inches, Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path
path=Path('Wordle_React_Project_Report.docx')
doc=Document(path)
replacements={
'(React, n.d.-a; React, n.d.-c).':'(React, n.d.).',
'(React, n.d.-b).':'(Mozilla Contributors, n.d.).',
'The physical keyboard listener is registered in a React Effect and removed in its cleanup function. React describes Effects as a way to synchronize with external systems, including browser APIs; cleanup prevents stale event listeners from accumulating when a component is removed or the handler changes (Mozilla Contributors, n.d.). The implementation declares its handler dependencies so that it responds to current game state.':'The physical keyboard listener is registered in a React Effect and removed in its cleanup function. React recommends cleanup when an Effect subscribes to an external system, which prevents stale event listeners from accumulating when a component is removed or the handler changes (React, n.d.). The listener uses the browser’s keydown event to read keys such as letters, Enter, and Backspace (Mozilla Contributors, n.d.).',
'This establishes a predictable boundary between the editable row and the submitted rows.':'This establishes a predictable boundary between the editable row and the submitted rows. Keeping all game controls operable from a keyboard follows the keyboard-operability principle in WCAG 2.2 (World Wide Web Consortium, 2023).',
'The browser address is printed in the terminal. To create a production bundle, run npm run build. The archive prepared for submission excludes node_modules and generated build output so it remains compact and can be restored using the lockfile.':'The browser address is printed by Vite’s development server (Vite, n.d.). To create a production bundle, run npm run build. The archive prepared for submission excludes node_modules and generated build output so it remains compact and can be restored using the lockfile.'
}
for para in doc.paragraphs:
    old=para.text
    new=old
    for a,b in replacements.items():
        if a in new: new=new.replace(a,b)
    if new != old:
        for run in para.runs: run.text=''
        para.runs[0].text=new if para.runs else None
        if not para.runs: para.add_run(new)
# Replace all reference paragraphs after References and before Project Artifacts.
paras=doc.paragraphs
ref_i=next(i for i,x in enumerate(paras) if x.text=='References')
end_i=next(i for i,x in enumerate(paras) if x.text=='Project Artifacts')
old_refs=paras[ref_i+1:end_i]
for para in old_refs:
    para._element.getparent().remove(para._element)
anchor=doc.paragraphs[ref_i]._p
refs=[
('Mozilla Contributors. (n.d.). ', 'Element: keydown event. ', 'MDN Web Docs. https://developer.mozilla.org/en-US/docs/Web/API/Element/keydown_event'),
('React. (n.d.). ', 'State: A component’s memory. ', 'https://react.dev/learn/state-a-components-memory'),
('Vite. (n.d.). ', 'Getting started. ', 'https://vite.dev/guide/'),
('World Wide Web Consortium. (2023, October 5). ', 'Web Content Accessibility Guidelines (WCAG) 2.2. ', 'https://www.w3.org/TR/2023/REC-WCAG22-20231005/'),
]
for author,title,url in refs:
    p=OxmlElement('w:p')
    anchor.addnext(p); anchor=p
    pPr=OxmlElement('w:pPr')
    ind=OxmlElement('w:ind'); ind.set(qn('w:left'),'720'); ind.set(qn('w:hanging'),'720'); pPr.append(ind)
    spacing=OxmlElement('w:spacing'); spacing.set(qn('w:after'),'160'); pPr.append(spacing)
    p.append(pPr)
    def addrun(text, italic=False):
        r=OxmlElement('w:r'); rp=OxmlElement('w:rPr')
        if italic: rp.append(OxmlElement('w:i'))
        r.append(rp)
        t=OxmlElement('w:t'); t.text=text; r.append(t); p.append(r)
    addrun(author); addrun(title,True); addrun(url)
doc.save('Wordle_React_Project_Report_APA.docx')
print('Updated four distinct source families with matching in-text citations and APA-style references.')

