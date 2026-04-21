from pathlib import Path
import glob, os
import sys

def findPath(paths):
    for p in paths:
        print(p)
        if p.is_file():
            return p
    raise "Path not Found"
    

try:
    if os.name == 'nt':
        pws = findPath([Path("C:/") / "Windows" / "System32" / "WindowsPowerShell" / "v1.0" / "powershell.exe"])
        print('PptxConverter is: {}'.format(pws))
        pythonExec = Path(sys.executable)
        print('Python Interpreter is: {}'.format(pythonExec))
        drawioExec = findPath( [Path("C:/") / "Portable" / "DrawIO" / "draw.io.exe", Path("C:/") / "Program Files" / "draw.io" / "draw.io.exe" ])
        inkscapeExec = findPath( [Path("C:/") / "Program Files" / "Inkscape" / "bin" / "inkscape.exe"])
    else:
        pythonExec = Path(sys.executable)
        print('Python Interpreter is: {}'.format(pythonExec))
        drawioExec = 'drawio'
        inkscapeExec = 'inkscape'
except:
    print("WARNING: Could not find drawio or inkscape or pws")

# "C:\Program Files\Inkscape\bin\inkscape.exe"
def func_cmd_drawio_pdf(drawioFile, pdfFile):
    return f"\"{drawioExec}\" {drawioFile} --crop -x -f pdf -o {pdfFile}"

def func_cmd_drawio_png(drawioFile, pngFile):
    return f"\"{drawioExec}\" {drawioFile} --crop -x -t --scale 8 -f png -o {pngFile}"

def func_cmd_svg_pdf(svgFile, pdfFile):
    return f"\"{inkscapeExec}\" {svgFile} --export-area-drawing --export-type=pdf --export-filename={pdfFile}"

def func_cmd_svg_png(svgFile, pngFile):
    return f"\"{inkscapeExec}\" {svgFile} --export-area-drawing --export-type=png --export-filename={pngFile} --export-dpi=400"

def func_cmd_py_pdf(pythonFile, pdfFile):
    return f"\"{pythonExec}\" {pythonFile}"

def func_cmd_pptx_pdf(pptx, pdfFile):
    print(pws)
    return f"\"{pws}\" .\presentation-convert.ps1"

def task_drawio():
    """Generate pdf of all .drawio files."""
    for drawio in glob.glob("*.drawio"):
        pathDrawio = Path(drawio)
        pathPdf = Path("out") / pathDrawio.with_suffix('.pdf')
        yield {
            'name': pathDrawio,
            'actions': [func_cmd_drawio_pdf(pathDrawio, pathPdf)],
            'file_dep': [pathDrawio],
            'targets': [pathPdf]
        }

def task_drawio_png():
    """Generate pdf of all .drawio files."""
    for drawio in glob.glob("*.drawio"):
        pathDrawio = Path(drawio)
        pathPng = Path("out") / pathDrawio.with_suffix('.png')
        yield {
            'name': pathDrawio,
            'actions': [func_cmd_drawio_png(pathDrawio, pathPng)],
            'file_dep': [pathDrawio],
            'targets': [pathPng]
        }

def task_svg():
    """Generate pdf of all .svg files."""
    for svg in glob.glob("*.svg"):
        pathSvg = Path(svg)
        pathPdf = Path("out") / pathSvg.with_suffix('.pdf')
        pngPath = Path("out") / pathSvg.with_name(pathSvg.stem.replace('.drawio', '') + '.png')

        yield {
            'name': pathSvg,
            'actions': [func_cmd_svg_pdf(pathSvg, pathPdf), func_cmd_svg_png(pathSvg, pngPath)],
            'file_dep': [pathSvg],
            'targets': [pathPdf, pngPath]
        }

def task_pptx():
    """Generate pdf for presentation.pptx"""
    pathPptx = Path(glob.glob("*.pptx")[0])
    pathPdf = pathPptx.with_suffix('.txt')
    yield {
        'name': pathPptx,
        'actions': [func_cmd_pptx_pdf(pathPptx, pathPdf)],
        'file_dep': [pathPptx],
        'targets': [pathPdf]
    }

def task_python():
    """Generate pdf of .py file."""   
    for py in glob.glob("*.py"):
        if py == "dodo.py":
            continue

        pathPy = Path(py)
        pathPdf = pathPy.with_suffix('.pdf')

        path = pathPy.parents[0]
        
        yield {
            'name': pathPy,
            'actions': [func_cmd_py_pdf(pathPy, pathPdf)],
            'file_dep': [pathPy],
            'targets': [pathPdf]
        }
