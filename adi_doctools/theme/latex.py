_admonition_border = '0.8pt'

_admonition_accent = {
    'note': '0,103,185',
    'hint': '41,150,100',
    'tip': '41,150,100',
    'seealso': '41,150,100',
    'important': '221,122,33',
    'caution': '221,122,33',
    'warning': '221,122,33',
    'attention': '174,80,80',
    'danger': '174,80,80',
    'error': '174,80,80',
    'todo': '113,0,255',
}

# Must not contain blank lines: inside \sphinxsetup{} they become \par
_admonitions = ''.join(
    f'''
        div.{t}_border-TeXcolor={{RGB}}{{{c}}},
        div.{t}_border-width={_admonition_border},
        div.{t}_border-radius=3pt,
        div.{t}_background-TeXcolor=white,
        div.{t}_title-background-TeXcolor=white,
        div.{t}_title-foreground-TeXcolor=black,''' for t, c in _admonition_accent.items())

latex_elements = {
    'papersize': 'letterpaper',
    'pointsize': '10pt',
    'fncychap': '',

    'fontpkg': r'''
\usepackage{fontspec}
\defaultfontfeatures{Scale=MatchLowercase}
\setmainfont{Inter}
\setsansfont{Barlow}
\setmonofont{JetBrains Mono}[Scale=0.75]
''',

    'preamble': r'''

\usepackage{enumitem}
\setlistdepth{9}
\renewlist{itemize}{itemize}{9}
\setlist[itemize,1]{label=\textbullet}
\setlist[itemize,2]{label=--}
\setlist[itemize,3]{label=\textasteriskcentered}
\setlist[itemize,4]{label=\textperiodcentered}
\setlist[itemize,5]{label=\textbullet}
\setlist[itemize,6]{label=--}
\setlist[itemize,7]{label=\textasteriskcentered}
\setlist[itemize,8]{label=\textperiodcentered}
\setlist[itemize,9]{label=\textbullet}

% Modern typography
\usepackage{microtype}

% Better tables
\usepackage{booktabs}
\usepackage{longtable}

% Improved spacing
\usepackage{parskip}
\setlength{\parindent}{0pt}
\setlength{\parskip}{6pt plus 2pt minus 1pt}

% Modern colors for links and code
\usepackage{xcolor}
\definecolor{linkcolor}{RGB}{0, 102, 204}
\definecolor{citecolor}{RGB}{0, 128, 0}
\definecolor{urlcolor}{RGB}{153, 51, 153}
\definecolor{codeborder}{RGB}{220, 220, 220}

% Hyperref customization
\hypersetup{
    colorlinks=true,
    linkcolor=linkcolor,
    citecolor=citecolor,
    urlcolor=urlcolor,
    bookmarksdepth=3,
}

% Analog Devices palette: blue, gray.500 for text, gray.400 for rules
\definecolor{adiblue}{RGB}{0, 103, 185}
\definecolor{adigray}{RGB}{132, 139, 149}
\definecolor{adirule}{RGB}{159, 164, 173}

% Modern section headings
\usepackage{titlesec}
\titleformat{\chapter}[display]
  {\normalfont\sffamily\bfseries}
  {\large\color{adigray}\MakeUppercase{\chaptertitlename}\ \thechapter}{4pt}
  {\fontsize{22}{26}\selectfont}
\titlespacing*{\chapter}{0pt}{0pt}{14pt}
\titleformat{\section}
  {\normalfont\Large\bfseries\sffamily}{\thesection}{0.75em}{}
\titlespacing*{\section}{0pt}{20pt plus 4pt minus 2pt}{8pt}
\titleformat{\subsection}
  {\normalfont\large\bfseries\sffamily}{\thesubsection}{0.75em}{}
\titlespacing*{\subsection}{0pt}{14pt plus 3pt minus 2pt}{6pt}
\titleformat{\subsubsection}
  {\normalfont\normalsize\bfseries\sffamily}{\thesubsubsection}{0.75em}{}
\titlespacing*{\subsubsection}{0pt}{12pt plus 3pt minus 2pt}{4pt}
\titleformat{\paragraph}
  {\normalfont\normalsize\bfseries\sffamily}{\theparagraph}{0.75em}{}
\titlespacing*{\paragraph}{0pt}{10pt plus 2pt minus 2pt}{3pt}

% Code block styling
\fvset{
    frame=leftline,
    framesep=3mm,
    rulecolor=\color{codeborder},
    numbersep=3mm,
    fontsize=\small,
}

% Better captions
\usepackage{caption}
\captionsetup{
    font={small,sf},
    labelfont={bf,sf},
    margin=10pt,
}

% Page headers/footers
\makeatletter
\usepackage{zref-lastpage}
\setlength{\headheight}{19pt}
\addtolength{\topmargin}{-5pt}
\newcommand{\adi@hdrfont}{\sffamily\footnotesize\color{adigray}}
\def\adi@pagestyle{}
\let\adi@orig@pagenumbering\pagenumbering
\renewcommand{\pagenumbering}[1]{\adi@orig@pagenumbering{#1}\def\adi@pagestyle{#1}}
\def\adi@arabic{arabic}
\newcommand{\adi@pagecount}{%
  \adi@hdrfont\thepage
  \ifx\adi@pagestyle\adi@arabic\ of \zref@extractdefault{LastPage}{page}{\thepage}\fi}
\newcommand{\adi@site}{%
  \adi@hdrfont\href{https://www.analog.com}{\color{adiblue}analog.com}}
\fancypagestyle{normal}{
  \fancyhf{}
  \fancyhead[RO]{\adi@hdrfont\nouppercase{\rightmark}}
  \fancyhead[LE]{\adi@hdrfont\nouppercase{\leftmark}}
  \fancyfoot[RO,LE]{\adi@pagecount}
  \fancyfoot[LO,RE]{\adi@site}
  \renewcommand{\headrulewidth}{0.4pt}
  \renewcommand{\footrulewidth}{0pt}
  \renewcommand{\headrule}{\hbox to\headwidth{\color{adirule}\leaders\hrule height \headrulewidth\hfill}}
}
\fancypagestyle{plain}{
  \fancyhf{}
  \fancyfoot[RO,LE]{\adi@pagecount}
  \fancyfoot[LO,RE]{\adi@site}
  \renewcommand{\headrulewidth}{0pt}
  \renewcommand{\footrulewidth}{0pt}
}
\pagestyle{normal}
\makeatother

% Admonition divider below the title, same width as the border
\makeatletter
\patchcmd{\sphinxdotitlerow}
  {\spx@boxes@border@bottom =\z@}
  {\spx@boxes@border@bottom=''' + _admonition_border + r'''\relax}
  {}{\PackageWarning{adi}{Could not patch the admonition title divider}}
\makeatother

% Allow inline literals to break after underscores
\makeatletter
\protected\def\adi@codeunderscore{\discretionary{\textunderscore}{}{\textunderscore}}
\let\adi@orig@sphinxcode\sphinxcode
\protected\def\sphinxcode#1{{\let\_\adi@codeunderscore\adi@orig@sphinxcode{#1}}}
\makeatother
\setlength{\tymin}{50pt}

% Gray rules
\arrayrulecolor{adirule}
\renewcommand{\footnoterule}{\kern-3pt{\color{adirule}\hrule width 0.4\columnwidth height 0.4pt}\kern 2.6pt}

% Better spacing in lists
\usepackage{enumitem}
\setlist{itemsep=2pt,parsep=2pt,topsep=4pt}

% If a rendered image is taller than the remaining page space,
% break to a new page first.
\makeatletter
% Left/right aligned figures (Sphinx emits \begin{wrapfigure}{r|l}{<width or 0pt>}).
% With wrapstuff, text wraps around them and the wrap is cleared before any
% element that cannot wrap (headings, lists, boxes, tables, code, floats).
% Figures wider than half the line, or without wrapstuff, are only aligned.
\newcommand{\adi@wrap@block}[2]{%
  \begin{figure}[H]%
  \let\sphinxincludegraphics\adi@orig@sphinxincludegraphics
  \if l#1\def\adi@wrapfill{\hfill}\else\hfill\def\adi@wrapfill{}\fi
  \begin{varwidth}{#2}\capstart
  \def\adi@wrap@end{\end{varwidth}\adi@wrapfill\end{figure}}%
}
\newcommand{\adi@wrap@stuff}[2]{%
  \begin{wrapstuff}[#1, type=figure, width=#2]%
  \let\sphinxincludegraphics\adi@orig@sphinxincludegraphics
  \capstart
  % Sphinx follows the figure with \mbox{}\par\vskip-\dimexpr\baselineskip+\parskip,
  % a wrapfig workaround. The negative skip moves the text up without
  % wrapstuff noticing, so the clear would end one line short: give it back.
  \def\adi@wrap@end{\end{wrapstuff}%
    \AddToHookNext{para/after}{\vskip\dimexpr\baselineskip+\parskip\relax}}%
}
\newcommand{\adi@wrapclear}{\ifinner\else\wrapstuffclear\fi}
\IfFileExists{wrapstuff.sty}{%
  \usepackage{wrapstuff}
  \wrapstuffset{hsep=1.5em, vsep=4pt}
  \AtBeginDocument{%
    \preto\chapter{\adi@wrapclear}%
    \preto\section{\adi@wrapclear}%
    \preto\subsection{\adi@wrapclear}%
    \preto\subsubsection{\adi@wrapclear}%
    \preto\paragraph{\adi@wrapclear}%
    \preto\sphinxattablestart{\adi@wrapclear}%
  }
  \AddToHook{env/itemize/before}{\adi@wrapclear}
  \AddToHook{env/enumerate/before}{\adi@wrapclear}
  \AddToHook{env/description/before}{\adi@wrapclear}
  \AddToHook{env/sphinxadmonition/before}{\adi@wrapclear}
  \AddToHook{env/sphinxseealso/before}{\adi@wrapclear}
  \AddToHook{env/sphinxtodo/before}{\adi@wrapclear}
  \AddToHook{env/sphinxVerbatim/before}{\adi@wrapclear}
  \AddToHook{env/sphinxShadowBox/before}{\adi@wrapclear}
  \AddToHook{env/sphinxuseclass/before}{\adi@wrapclear}
  \AddToHook{env/longtable/before}{\adi@wrapclear}
  \AddToHook{env/figure/before}{\adi@wrapclear}
  \AddToHook{env/equation/before}{\adi@wrapclear}
  \AddToHook{env/align/before}{\adi@wrapclear}
  \AddToHook{env/wrapfigure/before}{\adi@wrapclear}
  \AddToHook{enddocument}{\adi@wrapclear}
}{%
  \let\adi@wrap@stuff\adi@wrap@block
}
\renewenvironment{wrapfigure}[3][]{%
  \setlength{\dimen@}{#3}%
  \ifdim\dimen@=\z@ \dimen@\linewidth\fi
  \ifdim\dimen@>\linewidth \dimen@\linewidth\fi
  \ifdim\dimen@>.5\linewidth
    \expandafter\adi@wrap@block
  \else
    \expandafter\adi@wrap@stuff
  \fi{#2}{\dimen@}%
}{\adi@wrap@end}
\let\adi@orig@sphinxincludegraphics\sphinxincludegraphics
\renewcommand{\sphinxincludegraphics}[2][]{%
  \setbox0=\hbox{\adi@orig@sphinxincludegraphics[#1]{#2}}%
  \ifdim\ht0>\dimexpr\pagegoal-\pagetotal-\baselineskip\relax
    \clearpage
  \fi
  \box0\relax
}
\makeatother
''',

    'sphinxsetup': '''
        verbatimwithframe=true,
        verbatimwrapslines=true,
        verbatimhintsturnover=true,
        VerbatimColor={RGB}{255,255,255},
        VerbatimBorderColor={RGB}{220,220,220},
        InnerLinkColor={RGB}{0,102,204},
        OuterLinkColor={RGB}{153,51,153},''' + _admonitions + '''
    ''',

    'maketitle': r'''
\begin{titlepage}
    \begin{center}
        \vspace*{2cm}

        {\Huge\sffamily\bfseries Doctools Documentation}

        \vspace{1cm}

        {\Large\sffamily Version 0.4}

        \vspace{2cm}

        {\large\sffamily Analog Devices, Inc.}

        \vfill

        {\sffamily\today}
    \end{center}
\end{titlepage}
''',
}
