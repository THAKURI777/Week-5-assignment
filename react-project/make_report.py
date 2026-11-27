from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path

out = Path('Wordle_React_Project_Report.docx')
doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(.72)
sec.bottom_margin = Inches(.72)
sec.left_margin = Inches(.82)
sec.right_margin = Inches(.82)

styles = doc.styles
styles['Normal'].font.name = 'Aptos'
styles['Normal']._element.rPr.rFonts.set(qn('w:eastAsia'), 'Aptos')
styles['Normal'].font.size = Pt(10.5)
styles['Normal'].paragraph_format.space_after = Pt(6)
for stylename in ('Title','Heading 1','Heading 2'):
    styles[stylename].font.name = 'Aptos Display'
    styles[stylename]._element.rPr.rFonts.set(qn('w:eastAsia'), 'Aptos Display')
    styles[stylename].font.color.rgb = RGBColor(0,0,0)
styles['Heading 1'].font.size = Pt(16)
styles['Heading 1'].font.bold = True
styles['Heading 1'].paragraph_format.space_before = Pt(2)
styles['Heading 1'].paragraph_format.space_after = Pt(8)
styles['Heading 2'].font.size = Pt(12)
styles['Heading 2'].font.bold = True

# footer page number field
footer = sec.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
run=footer.add_run('CSE 230 | Wordle React Project  •  ')
run.font.size=Pt(8); run.font.color.rgb=RGBColor(100,100,100)
fld=OxmlElement('w:fldSimple'); fld.set(qn('w:instr'),'PAGE'); footer._p.append(fld)

def p(text='', boldlead=None, align=None):
    para=doc.add_paragraph()
    if align is not None: para.alignment=align
    if boldlead and text.startswith(boldlead):
        para.add_run(boldlead).bold=True; para.add_run(text[len(boldlead):])
    else: para.add_run(text)
    return para

def heading(text, level=1):
    doc.add_heading(text, level=level)

def callout(title, text, height_lines=4):
    table=doc.add_table(rows=1, cols=1)
    table.autofit=False
    cell=table.cell(0,0)
    cell.width=Inches(6.5)
    cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
    tcPr=cell._tc.get_or_add_tcPr()
    shade=OxmlElement('w:shd'); shade.set(qn('w:fill'),'F1F4F7'); tcPr.append(shade)
    margins=OxmlElement('w:tcMar')
    for side,val in [('top','150'),('start','180'),('bottom','150'),('end','180')]:
        node=OxmlElement('w:'+side); node.set(qn('w:w'),val); node.set(qn('w:type'),'dxa'); margins.append(node)
    tcPr.append(margins)
    para=cell.paragraphs[0]
    para.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=para.add_run(title+'\n'); r.bold=True; r.font.color.rgb=RGBColor(40,70,90); r.font.size=Pt(10)
    r=para.add_run(text+'\n' * max(1,height_lines-1)); r.italic=True; r.font.size=Pt(9); r.font.color.rgb=RGBColor(90,90,90)
    doc.add_paragraph().paragraph_format.space_after=Pt(1)

def pagebreak(): doc.add_page_break()

# PAGE 1 — cover
for _ in range(3): doc.add_paragraph()
t=doc.add_paragraph(style='Title'); t.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=t.add_run('Wordle Game React Project Report'); r.bold=True; r.font.size=Pt(28)
sub=doc.add_paragraph(); sub.alignment=WD_ALIGN_PARAGRAPH.CENTER
rr=sub.add_run('A component-based five-letter puzzle application'); rr.font.size=Pt(13); rr.font.color.rgb=RGBColor(70,90,105)
for _ in range(3): doc.add_paragraph()
for line in ['Student: [Enter student name]','Course: CSE 230 Web Design and Development','Instructor: [Enter instructor name]','Institution: [Enter institution]','Submission date: November 27, 2026']:
    para=doc.add_paragraph(); para.alignment=WD_ALIGN_PARAGRAPH.CENTER; para.add_run(line).font.size=Pt(12)
for _ in range(2): doc.add_paragraph()
para=doc.add_paragraph(); para.alignment=WD_ALIGN_PARAGRAPH.CENTER
run=para.add_run('Repository: [Add the public GitHub URL after publishing]'); run.italic=True; run.font.size=Pt(10)
pagebreak()

# PAGE 2
heading('Introduction')
p('This project implements a Wordle-style single-page puzzle in React. A player has six attempts to identify a hidden five-letter target. After each valid-length guess is submitted, each letter tile receives a color: green for a correct letter in the correct position, yellow for a letter that appears elsewhere in the target, and gray for a letter not remaining in the target. The same information is reflected on the virtual keyboard.')
p('The application is organized around a small component tree and a single owner for game state. This structure makes the relationship between input, submitted guesses, board rows, and keyboard feedback clear. React state is appropriate for values that must persist between renders and update the displayed interface when changed (React, n.d.-a; React, n.d.-c).')
heading('Project Objectives',2)
for item in [
    'Render exactly six guess rows, with five tiles in each row.',
    'Support both physical keyboard input and a clickable virtual keyboard.',
    'Limit each active guess to five alphabetic characters and support Backspace and Enter.',
    'Score submitted guesses with duplicate-letter-aware green, yellow, and gray feedback.',
    'End the round on a correct guess or after six unsuccessful guesses, with a restart option.'
]:
    para=doc.add_paragraph(style='List Bullet'); para.add_run(item)
heading('Scope')
p('The supplied project uses a fixed target word, SMILE, and focuses on the requested game mechanics rather than a daily puzzle service, dictionary lookup, statistics, or persistent storage. The Enter handler checks the five-character length but does not verify guesses against a dictionary. This scope is reflected in the implementation description and should be understood when evaluating the project.')
pagebreak()

# PAGE 3
heading('Implementation and Component Architecture')
p('The entry file, src/main.jsx, mounts the game component from src/components/week5/App.jsx. The game component owns solutionWord, currentGuess, pastGuesses, gameStatus, and a short validation message. The board, rows, tiles, virtual keyboard, and end-of-game modal receive values and event handlers through props. This keeps the game rules centralized while allowing display elements to remain small and reusable.')
p('GameBoard creates six rows. For each row, it selects the corresponding submitted guess, the current in-progress guess, or an empty string. Row turns submitted guesses into evaluation results and Tile applies the matching CSS status class. The keyboard layout is represented as three arrays, and each key button calls the same input handler used by physical keyboard events.')
p('The physical keyboard listener is registered in a React Effect and removed in its cleanup function. React describes Effects as a way to synchronize with external systems, including browser APIs; cleanup prevents stale event listeners from accumulating when a component is removed or the handler changes (React, n.d.-b). The implementation declares its handler dependencies so that it responds to current game state.')
callout('Figure 1. Source code screenshot insertion point', 'Insert an actual screenshot from the editor showing App.jsx state declarations and the GameBoard component tree. The screenshot was not captured in this preparation session.', 5)
heading('State Flow',2)
p('A physical keydown or virtual button click enters handleInput. Letter input appends an uppercase A–Z character only while the current guess is shorter than five characters. Backspace removes the last character. Enter leaves an incomplete guess unsubmitted and shows a message; a complete guess is appended to pastGuesses and clears the active row. A terminal game status prevents further input until the player restarts.')
pagebreak()

# PAGE 4
heading('Input Handling and Guess Evaluation')
p('The shared input handler recognizes alphabetic characters with a single-character A–Z expression. It ignores other keys and refuses letters once five characters are present. Backspace uses a safe string slice, so pressing it on an empty guess leaves the guess empty. Enter checks the active guess length before adding it to the history. This establishes a predictable boundary between the editable row and the submitted rows.')
p('The evaluateGuess function uses two passes. First, it marks exact-position matches as correct and removes those target letters from a remaining-letter pool. Second, it scans unmatched guess positions and marks a letter present only when it can consume one remaining target occurrence. This two-pass method handles repeated letters without marking too many copies yellow.')
p('Keyboard colors are derived from the same evaluation results. For each letter, a priority order of absent, present, and correct ensures that a later stronger result replaces a weaker one. The board and virtual keyboard therefore communicate consistent information. The state matrix is represented by the guesses and their computed results rather than storing a separate mutable color matrix.')
callout('Figure 2. Source code screenshot insertion point', 'Insert an actual editor screenshot of gameLogic.js showing evaluateGuess and getKeyStatuses. Include enough code context to read the two-pass scoring and status priority.', 5)
heading('End States',2)
p('A submitted guess equal to SMILE sets the status to WON. If it is not correct and becomes the sixth submitted guess, the status changes to LOST. Either state opens a modal that reveals the target and offers Play Again. Restart clears the current guess, guess history, game status, and message; the fixed solution remains the same for the next round.')
pagebreak()

# PAGE 5
heading('Results and Application Evidence')
p('A production build was generated successfully with the project’s Vite build script. The build output contains the application HTML, bundled JavaScript, and CSS. Source review confirms that the game constructs six rows with five tiles per row, shares the input handler across physical and virtual controls, computes duplicate-aware letter feedback, syncs keyboard colors, blocks input after a terminal status, and provides a restart button.')
p('Interactive browser verification and screen capture could not be completed in this session because the local Vite preview was unreachable from the available in-app browser. Accordingly, this report does not claim that a live walkthrough was recorded or that the visible UI was verified in a browser. Replace the evidence area below with a real screenshot taken after opening the project in a local browser.')
callout('Figure 3. Application output screenshot insertion point', 'Insert a genuine browser screenshot of the running game. For strong evidence, show the board, virtual keyboard, and a submitted guess with green, yellow, and gray feedback.', 8)
heading('Repository',2)
p('Public GitHub URL: [Add the verified repository URL after publishing the codebase.] The link should point to the public repository containing the source project, README, and dependency lockfile.')
heading('Reproduction',2)
p('From the project directory, install dependencies with npm install and start Vite with npm run dev. The browser address is printed in the terminal. To create a production bundle, run npm run build. The archive prepared for submission excludes node_modules and generated build output so it remains compact and can be restored using the lockfile.')
pagebreak()

# PAGE 6
heading('Conclusion')
p('The project provides the core structure and logic for a six-attempt, five-letter Wordle-style game. Its React state model keeps the active guess, completed guesses, and status coordinated, while small components separate board rendering from input and scoring. The two-pass scoring function and keyboard priority mapping support familiar letter feedback, including repeated letters. A production build completed successfully.')
p('Before submission, the student should replace the cover-page fields, insert the requested live application and source screenshots, record the 3–5 minute operational walkthrough, publish the project to a public GitHub repository, and replace the repository placeholder with the verified link. These evidence and publication items are left as explicit placeholders because this session could not access a local browser preview or an authenticated GitHub publishing connection.')
heading('References')
refs=[
    ('React. (n.d.-a). ', 'State: A component’s memory. ', 'https://react.dev/learn/state-a-components-memory'),
    ('React. (n.d.-b). ', 'Synchronizing with Effects. ', 'https://react.dev/learn/synchronizing-with-effects'),
    ('React. (n.d.-c). ', 'useState. ', 'https://react.dev/reference/react/useState'),
]
for lead,title,url in refs:
    para=doc.add_paragraph(); para.paragraph_format.left_indent=Inches(.5); para.paragraph_format.first_line_indent=Inches(-.5); para.paragraph_format.space_after=Pt(8)
    para.add_run(lead); run=para.add_run(title); run.italic=True; para.add_run(url)
heading('Project Artifacts',2)
p('Project folder: react-project. Archive: prepared separately with the source and README. The report should be finalized only after screenshots and the public repository URL have been added.')

# Keep body paragraphs accessible and avoid splitting short lines across pages.
for para in doc.paragraphs:
    para.paragraph_format.widow_control=True

doc.save(out)
print(out.resolve())
