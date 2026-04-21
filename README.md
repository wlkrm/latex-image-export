# Latex image export

## Features
Export images from base formats automatically, but only rerender the images, for which the base file has actally changed.

## Installation
If Powerpoint is needed, Windows is mandatory.

```ps
python3 -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

## Usage
Simply add the sources of your images.
Currently, the supported formats are:
- Plain .svg, e.g., Inkscape
- .drawio
- .drawio.svg
- .py (any python script that emits images to disc)
- powerpoint

### Powerpoint
For powerpoint images simply 
- add new slides to `presentation.pptx`.
- add the name you want the output file to have as a new line to `presentation.txt` (without file extension, they are added automatically)

For cropping in latex when importing the exported .pptx slides you can use the ruler in `presentation.pptx`. E.g., for the first slide:

![alt text](README.png)

```tex
\begin{figure}[h]
    \centering
    % trim=<left> <bottom> <right> <top>
    \includegraphics[trim=0.2cm 8.8cm 0.2cm 1.0cm,clip,width=0.6\textwidth]{out/00_Powerpoint_Beispiel_1.pdf}
    \caption{An example image}
    \label{fig:example}
\end{figure}
```

### Run the export scripts
```ps1
mkdir out
.\convert_images.cmd
```