from pathlib import Path
import random, html, re
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, KeepTogether, Table, TableStyle
from reportlab.platypus.tableofcontents import TableOfContents
ROOT=Path.cwd(); TMP=ROOT/'tmp/pdfs'; OUT=ROOT/'output/pdf/Real_Analysis_100_MCQs_50_Solved_Proofs.pdf'
fontdir=Path('/Users/zsres/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/libreoffice-headless/libreoffice/LibreOfficeDev.app/Contents/Resources/fonts/truetype')
for name,f in [('DV','DejaVuSans.ttf'),('DVB','DejaVuSans-Bold.ttf'),('DVI','DejaVuSans-Oblique.ttf')]:
 pdfmetrics.registerFont(TTFont(name,str(fontdir/f)))
pdfmetrics.registerFontFamily('DV',normal='DV',bold='DVB',italic='DVI',boldItalic='DVB')
navy=colors.HexColor('#153249'); teal=colors.HexColor('#087F83'); gray=colors.HexColor('#536373')
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyRA',fontName='DV',fontSize=9.5,leading=14.4,spaceAfter=7,textColor=navy))
styles.add(ParagraphStyle(name='SmallRA',parent=styles['BodyRA'],fontSize=8.3,leading=12,spaceAfter=5))
styles.add(ParagraphStyle(name='TipRA',parent=styles['SmallRA'],textColor=teal,spaceBefore=3,spaceAfter=12))
styles.add(ParagraphStyle(name='H1RA',fontName='DVB',fontSize=20,leading=26,textColor=navy,spaceAfter=15,spaceBefore=2))
styles.add(ParagraphStyle(name='H2RA',fontName='DVB',fontSize=13,leading=18,textColor=teal,spaceAfter=12,spaceBefore=7,keepWithNext=True))
styles.add(ParagraphStyle(name='H3RA',fontName='DVB',fontSize=10.5,leading=15,textColor=navy,spaceAfter=7,spaceBefore=9,keepWithNext=True))
styles.add(ParagraphStyle(name='CoverRA',fontName='DVB',fontSize=35,leading=41,textColor=navy,spaceAfter=20))
styles.add(ParagraphStyle(name='DeckRA',fontName='DV',fontSize=15,leading=23,textColor=teal,spaceAfter=18))
def esc(x): return html.escape(x)
def p(x,sty='BodyRA'): return Paragraph(esc(x),styles[sty])
story=[]
def add(x,sty='BodyRA'):story.append(p(x,sty))
def heading(x,level=0):
 q=p(x,'H1RA' if level==0 else 'H2RA');q.tocLevel=level;story.append(q)
def newsec(x):story.append(PageBreak());heading(x)
def box(title,text):
 t=Table([[p(title,'H3RA')],[p(text)]],colWidths=[470]);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#EDF5F5')),('BOX',(0,0),(-1,-1),0.5,colors.HexColor('#BBDADA')),('LEFTPADDING',(0,0),(-1,-1),13),('RIGHTPADDING',(0,0),(-1,-1),13),('BOTTOMPADDING',(0,-1),(-1,-1),10)]));story.append(t);story.append(Spacer(1,12))
# Parse source content.
mcqs=[];mtopic=''
for line in (TMP/'mcq.txt').read_text().splitlines():
 if line.startswith('# '):mtopic=line[2:];continue
 if not line:continue
 q,c,*tail=line.split('|'); wrong=tail[:3];reason=tail[3]
 options=[(c,True)]+[(v,False) for v in wrong]
 random.Random(1105+len(mcqs)).shuffle(options)
 key='ABCD'[next(i for i,v in enumerate(options) if v[1])]
 mcqs.append(dict(id=len(mcqs)+1,topic=mtopic,q=q,opts=[v[0] for v in options],key=key,reason=reason))
proofs=[];ptopic='';lines=(TMP/'proofs.txt').read_text().splitlines();i=0
while i<len(lines):
 if lines[i].startswith('# '):ptopic=lines[i][2:];i+=1;continue
 if not lines[i]:i+=1;continue
 title,q,ans,tip=lines[i:i+4];proofs.append(dict(id=len(proofs)+1,topic=ptopic,title=title,q=q,ans=ans,tip=tip));i+=4
assert len(mcqs)==100 and len(proofs)==50
# Cover
story.append(Spacer(1,45));add('DSC-002  |  MATHEMATICAL METHODS','DeckRA');add('Real Analysis\nExam Practice Bank'.replace('\n',' '),'CoverRA');add('100 MCQs + 50 fully worked proofs and problems','DeckRA')
box('Based on the RA material in your workspace','Sets, functions, bounds, sequences, metrics, continuity, one-variable and multivariable derivatives, plus optimization practice from the available slides.')
add('Kaise use karein: pehle MCQ attempt karo, phir answer aur reason check karo. Proof padhne ke baad solution band karke khud poora likho. Formal answers English mein hain; short tips simple Hinglish mein hain.')
add('Prepared 5 November 2026','SmallRA')
add('These are notes-based probable practice types, not authenticated PYQs or a prediction of the actual paper. No finite bank can cover every possible question. The final exam coverage has not been confirmed.','SmallRA')
add('The attached screenshot is used only as evidence about exam instructions. It does not provide RA topics or a question-wise marks distribution.','SmallRA')
newsec('Read this first')
heading('What the screenshot actually tells us',1)
add('The visible instructions say Part A and Part B each carry 15 marks, with 40 minutes allotted per part and 80 minutes overall. For continuous assessment, only one MCQ option should be ticked; more than one receives zero. They also specify where answers should be written for the different assessments.')
add('The screenshot does not identify which part is RA, the number of MCQs, the number of proofs, negative marking for an incorrect single answer, or a chapter cutoff. The practice sets at the end are therefore illustrative, not official paper patterns.')
heading('Coverage and priority',1)
add('CORE marks foundational material and useful theorem/application practice found across the available notes and slides. It is a study priority chosen for this bank, not a claim about exam likelihood. EXTENSION marks the equality-constraint and KKT applications P48-P50; include them if these slides are in your assessed coverage. Other optimization questions are also included because those slide files are present.')
add('First revision pass: P01, P04-P06, P08-P10, P14-P17, P20-P21, P25-P29, P31, P34-P38, P41-P43 and P45-P46. Then attempt all remaining problems and the mixed practice sets.')
heading('Notation and assumptions',1)
add('Unless stated otherwise, N={1,2,...}; real-sequence convergence means convergence to a finite real number. Complements use one fixed universe. R and R^m carry the usual absolute-value/Euclidean metric except where another metric is named. Increasing/decreasing means weakly monotone. abs(x) means |x|; norm(v) means the Euclidean norm. x_n denotes a sequence term; x_(n,j) denotes its jth coordinate; floor(t) is the largest integer ≤t. Empty set is written in words in the MCQs.')
add('All MCQs have exactly one correct answer. Each proof answer includes the main hypotheses and argument; named standard tools such as Cauchy-Schwarz, Taylor expansion and the mean value theorem are used where relevant. A theorem marked in the source as optional or without proof is not thereby claimed to be compulsory here.')
newsec('Contents')
toc=TableOfContents();toc.levelStyles=[ParagraphStyle(name='TOC0',fontName='DVB',fontSize=10.5,leading=17,leftIndent=0,firstLineIndent=0,spaceBefore=8,textColor=navy),ParagraphStyle(name='TOC1',fontName='DV',fontSize=9,leading=14,leftIndent=14,firstLineIndent=0,textColor=gray)];story.append(toc)
newsec('A. MCQs - attempt before checking')
add('Choose one option per question. Full answer key and explanations follow in Section B.','TipRA')
last=''
for m in mcqs:
 if m['topic']!=last:
  if last:story.append(PageBreak())
  heading(m['topic'],1);last=m['topic']
 block=[p(f"M{m['id']:03d}. {m['q']}",'H3RA')]
 # One option per line is easier for long mathematical distractors.
 for label,opt in zip('ABCD',m['opts']):block.append(p(f'{label}. {opt}','SmallRA'))
 block.append(Spacer(1,5));story.append(KeepTogether(block))
newsec('B. MCQ answer key and explanations')
heading('Quick key',1)
rows=[]
for base in range(0,100,10):
 rows.append([p('   '.join(f"{m['id']:03d} {m['key']}" for m in mcqs[base:base+5]),'SmallRA'),p('   '.join(f"{m['id']:03d} {m['key']}" for m in mcqs[base+5:base+10]),'SmallRA')])
t=Table(rows,colWidths=[240,240]);t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('ROWBACKGROUNDS',(0,0),(-1,-1),[colors.HexColor('#EEF5F5'),colors.white]),('LEFTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),6)]));story.append(t)
story.append(Spacer(1,15));last=''
for m in mcqs:
 if m['topic']!=last:heading(m['topic'],1);last=m['topic']
 story.append(KeepTogether([p(f"M{m['id']:03d} - {m['key']}. {m['opts']['ABCD'.index(m['key'])]}",'H3RA'),p(m['reason'])]))
newsec('C. Fully solved proofs and problems')
add('CORE and EXTENSION are revision labels, not exam predictions. Some numbered items contain several related parts; all parts are answered.','TipRA')
last=''
for v in proofs:
 if v['topic']!=last:
  if last:story.append(PageBreak())
  heading(v['topic'],1);last=v['topic']
 story.append(KeepTogether([p(f"P{v['id']:02d}. {v['title']}",'H3RA'),p('Question. '+v['q']),p('Answer / proof. '+v['ans']),p(v['tip'],'TipRA')]))
newsec('D. Three 40-minute practice sets')
add('Illustrative self-test only: each set totals 15 practice marks, matching the visible per-part total. The 5 MCQs × 1 mark + 2 proofs × 5 marks split is created for practice and is not an official distribution. Use no negative marks for this self-test; the screenshot does not establish a negative-marking rule.')
sets=[('Set 1 - foundations',['M001','M017','M022','M035','M053'],['P10','P20']),('Set 2 - continuity and derivatives',['M046','M061','M066','M075','M090'],['P35','P42']),('Set 3 - mixed, including optimization',['M026','M049','M064','M094','M099'],['P25','P50'])]
for title,ms,ps in sets:
 heading(title,1);add('MCQs (1 mark each): '+', '.join(ms)+'. Proofs/problems (5 marks each): '+', '.join(ps)+'.')
 add('MCQ check: '+'; '.join(f"{k}={mcqs[int(k[1:])-1]['key']}" for k in ms)+'. Full proof answers are at the indicated P-numbers.','SmallRA')
heading('Suggested timing and self-marking',1)
add('Use about 8 minutes for the five MCQs, 13 minutes per proof/problem, and 6 minutes to check answers. For a 5-mark proof self-check, award up to 1 for the correct statement/hypotheses, 1 for an appropriate construction or definition, 2 for the central argument, and 1 for completing the conclusion. This is a practice rubric, not a guarantee of examiner marking.')
add('For each mistake write its cause: concept, endpoint, quantifier, wrong inequality, missing hypothesis, algebra, or time. Retry the question on a blank page before rereading the solution.')
newsec('E. Last revision checklist')
items=[('Set identity','Choose an arbitrary x; translate some/every index correctly; finish both inclusions or use iff.'),('Supremum/infimum','Show it is a bound AND show no tighter bound works. Check attainment separately.'),('Sequence limit','Start with arbitrary ε>0; choose a positive integer N; prove the estimate for every n≥N.'),('Several cutoffs','Take their maximum. For vector convergence handle every coordinate.'),('Metric','Prove all axioms if valid; name one failed axiom and explicit points if invalid.'),('Open/closed','Specify the ambient metric; choose a positive radius; closed means complement open.'),('Continuity','One bad sequence disproves it. One good path does not prove it. For IVT check continuity and endpoint signs.'),('Differentiability','Use a linear approximation with error/norm(h)→0. Partials alone are insufficient.'),('Local optimization','Check interiority, stationarity, and definite versus semidefinite Hessian conditions.'),('Global/constrained optimization','Check existence, boundaries, feasibility, constraint qualifications and all relevant candidates.')]
for name,txt in items:add(name+'. '+txt)
heading('Corrections worth memorizing',1)
add('A real sequence has codomain R; its actual range need not be all of R. Countably infinite sets exist: infinite does not mean uncountable. For the discrete metric, the closed radius-1 ball is the entire space. Continuity of h∘f uses continuity of h at f(c). A first-order linear approximation is an approximation or an equality plus a remainder. At a monotone sequence supremum, use ≤ rather than demanding strict inequality. Standard KKT necessity needs an appropriate constraint qualification.')
newsec('F. Sources and coverage map')
add('Primary basis: local DSC-002/EC002 lecture PDFs and the handwritten RA notes already present in this workspace. Questions are restated examples or new variants and theorem exercises; they are not represented as prior exam questions. Solutions were written and checked for this bank, with corrections where source statements omit hypotheses or have slips. No internet sources or exam-frequency claims were used.')
source_rows=[('Sets, convexity, metrics','1_EC002_Set_261006_225857.pdf','PDF pp. 3-23','M001-M010, M051-M060; P01-P03, P07, P26-P30'),('Functions','2_EC002_Function_261006_224813.pdf','PDF pp. 3-20','M011-M020; P04-P06'),('Bounds','3_EC002_Bound_261006_224836.pdf','PDF pp. 3-11','M021-M030; P08-P13'),('Sequences','4_EC002_Sequence_261006_224848.pdf','PDF pp. 3-26','M031-M050; P14-P25'),('Continuity','5_EC002_Continuity_261006_224904.pdf','PDF pp. 5-13','M061-M070; P31-P36'),('Single-variable derivatives','EC002_Derivative_Single_Var-4.pdf','PDF pp. 3-16','M071-M080; P37-P40'),('Several-variable derivatives','EC002_Derivative_Many_Var-2.pdf','PDF pp. 3-18','M081-M090; P41-P44'),('Unconstrained optimization','1. Unconstrained_Optimization.pdf','PDF pp. 2-12','M091-M094; P45-P47'),('Equality constraints','2. Optimization_Equality_Constraints.pdf','PDF pp. 2-9','M095-M097; P48-P49'),('Inequality constraints','3. Optimization_Inequality_Constraints.pdf','PDF pp. 3-6','M098-M100; P50')]
for title,file,pages,mapping in source_rows:
 add(title,'H3RA');add(file+' | '+pages,'SmallRA');add(mapping,'SmallRA')
add('All above lecture files are under mathematical_methods/Real Analysis/Slides/. Page numbers refer to PDF page position, not the printed slide number. Related duplicate derivative slide decks were also consulted.','SmallRA')
heading('Handwritten-note support',1)
add("Byu's-Notes/: Sets lec 1_261007_183939.pdf; BOUND_261009_203646.pdf; SEQUENCE_261007_224724.pdf; Notes_261009_203531.pdf; NOTES_261011_225240.pdf. The existing real_analysis_questions.md and real_analysis_solving_strategy.md supplied a reviewed foundation for sets, bounds, sequences and metrics. Selected pages 1, 5 and 8 of DocScanner 01 Nov 2026 09-53 PM.pdf were visually checked for the later root, derivative and directional-derivative topics.",'SmallRA')
add('Supplementary standard exercises include limit uniqueness, squeeze, basic topology closure laws and completed second-order arguments. Their presence here is for coverage and understanding, not evidence that the teacher assigned every proof.','SmallRA')
class Doc(SimpleDocTemplate):
 def afterFlowable(self,flowable):
  if hasattr(flowable,'tocLevel'):
   level=flowable.tocLevel;txt=flowable.getPlainText();key='h'+str(self.seq.nextf('heading'))
   self.canv.bookmarkPage(key);self.canv.addOutlineEntry(txt,key,level=level,closed=False);self.notify('TOCEntry',(level,txt,self.page,key))
def page(c,d):
 c.saveState();w,h=A4
 c.setStrokeColor(colors.HexColor('#C4D7DF'));c.line(49,h-39,w-49,h-39)
 c.setFont('DV',8);c.setFillColor(gray);c.drawString(49,h-30,'DSC-002  /  REAL ANALYSIS  /  SOLVED PRACTICE')
 c.line(49,40,w-49,40);c.drawString(49,27,'Notes-based practice • 100 MCQs + 50 worked questions');c.drawRightString(w-49,27,str(d.page));c.restoreState()
doc=Doc(str(OUT),pagesize=A4,rightMargin=53,leftMargin=53,topMargin=56,bottomMargin=54,title='Real Analysis - 100 MCQs and 50 Solved Proofs',author='Study practice bank',pageCompression=1)
doc.multiBuild(story,onFirstPage=page,onLaterPages=page)
print(OUT)
print('MCQ key:', ' '.join(m['key'] for m in mcqs))
