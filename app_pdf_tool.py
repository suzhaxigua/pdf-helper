"""实战项目 1（Step 2）：PDF 合并 & 拆页 桌面弹窗版（用于打包成 Mac App）

运行方式（在终端执行）：
    uv run --directory /Users/liang/Documents/python-lab python /Users/liang/Documents/python-lab/app_pdf_tool.py
"""

import os
import subprocess
import sys
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, simpledialog

from pypdf import PdfReader

from project01_pdf_tool import extract_pages, merge_pdfs, merge_with_ranges


def open_file(path):
    """跨平台用系统默认程序打开文件（支持 macOS / Windows / Linux）。"""
    if sys.platform == "win32":
        os.startfile(str(path))
    elif sys.platform == "darwin":
        subprocess.run(["open", str(path)], check=False)
    else:
        subprocess.run(["xdg-open", str(path)], check=False)


def on_merge():
    """按钮 1：选择多个 PDF 合并为一个。"""
    # TODO 1: 用 filedialog.askopenfilenames 选择多个 PDF（注意是 askopenfilenames 多了个 s！）
    #   files = filedialog.askopenfilenames(
    #       title="按顺序选择要合并的 PDF（可按 Command 多选）",
    #       filetypes=[("PDF files", "*.pdf")],
    #   )
    #   如果 len(files) < 2: 弹窗提示至少选 2 个文件并 return
    files = filedialog.askopenfilenames(
        title="按顺序选择要合并的 PDF（Mac 按 Command / Win 按 Ctrl 多选）",
        filetypes=[("PDF files", "*.pdf")],
    )
    if len(files) < 2:
        messagebox.showinfo("提示", "请至少选择 2 个 PDF 文件。")
        return

    save_path = filedialog.asksaveasfilename(
        title="保存合并后的 PDF",
        defaultextension=".pdf",
        initialfile="merged.pdf",
        initialdir=str(Path(files[0]).parent) if files else None,
        filetypes=[("PDF files", "*.pdf")],
    )
    if not save_path:
        return

    try:
        merge_pdfs(list(files), save_path)
        messagebox.showinfo("完成", f"已合并 {len(files)} 份 PDF！\n{save_path}")
        open_file(save_path)
    except Exception as err:
        messagebox.showerror("出错了", f"合并失败：{err}")


def on_split():
    """按钮 2：选择一个 PDF，截取第 start 到 end 页。"""
    src = filedialog.askopenfilename(
        title="选择要拆分的 PDF 文件",
        filetypes=[("PDF files", "*.pdf")],
    )
    if not src:
        return
    total_pages = len(PdfReader(src).pages)

    # TODO 2: 用 simpledialog.askinteger 弹窗让用户输入起止页码：
    #   start_page = simpledialog.askinteger("起始页", "从第几页开始？（从 1 计数）", minvalue=1)
    #   if start_page is None: return
    #   end_page = simpledialog.askinteger("结束页", "到第几页结束？（包含该页）", minvalue=start_page)
    #   if end_page is None: return



    start_page = simpledialog.askinteger(
        "起始页",
        f"共 {total_pages} 页，从第几页开始？（从 1 计数）",
        initialvalue=1,
        minvalue=1,
        maxvalue=total_pages,
    )
    if start_page is None:
        return
    end_page = simpledialog.askinteger(
        "结束页",
        f"共 {total_pages} 页，到第几页结束？（包含该页）",
        initialvalue=total_pages,
        minvalue=start_page,
        maxvalue=total_pages,
    )
    if end_page is None:
        return

    save_path = filedialog.asksaveasfilename(
        title="保存截取后的 PDF",
        defaultextension=".pdf",
        initialfile=f"{Path(src).stem}_p{start_page}-{end_page}.pdf",
        initialdir=str(Path(src).parent),
        filetypes=[("PDF files", "*.pdf")],
    )
    if not save_path:
        return

    try:
        extract_pages(src, save_path, start_page, end_page)
        messagebox.showinfo("完成", f"已提取第 {start_page}–{end_page} 页！\n{save_path}")
        open_file(save_path)
    except Exception as err:
        messagebox.showerror("出错了", f"拆分失败：{err}")

def on_split_and_merge():
    """按钮 3：选择多个 PDF，按指定页码范围拆分后合并。"""
    files = filedialog.askopenfilenames(
        title="按顺序选择要拆分的 PDF（Mac 按 Command / Win 按 Ctrl 多选）",
        filetypes=[("PDF files", "*.pdf")],
    )
    if len(files) < 1:
        messagebox.showinfo("提示", "请至少选择 1 个 PDF 文件。")
        return

    specs = []
    for path in files:
        total_pages = len(PdfReader(path).pages)
        start_page = simpledialog.askinteger(
            f"{Path(path).name} 起始页",
            f"从第几页开始？（从 1 计数，共 {total_pages} 页）",
            initialvalue=1,
            minvalue=1,
            maxvalue=total_pages,
        )
        if start_page is None:
            return
        end_page = simpledialog.askinteger(
            f"{Path(path).name} 结束页",
            f"到第几页结束？（包含该页，共 {total_pages} 页）",
            initialvalue=total_pages,
            minvalue=start_page,
            maxvalue=total_pages,
        )
        if end_page is None:
            return
        specs.append((Path(path), start_page, end_page))

    save_path = filedialog.asksaveasfilename(
        title="保存拆分后合并的 PDF",
        defaultextension=".pdf",
        initialfile="merged.pdf",
        initialdir=str(Path(files[0]).parent) if files else None,
        filetypes=[("PDF files", "*.pdf")],
    )
    if not save_path:
        return

    try:
        merge_with_ranges(specs, save_path)
        messagebox.showinfo("完成", f"已拆分并合并 {len(specs)} 份 PDF！\n{save_path}")
        open_file(save_path)
    except Exception as err:
        messagebox.showerror("出错了", f"拆分并合并失败：{err}")


def run_app():
    root = tk.Tk()
    root.title("PDF 小助手")
    root.geometry("320x200")
    root.resizable(False, False)

    tk.Label(root, text="请选择要执行的操作：", font=("Helvetica", 14)).pack(pady=(20, 12))
    tk.Button(root, text="合并多个 PDF", width=20, command=on_merge).pack(pady=6)
    tk.Button(root, text="截取 / 拆分指定页码", width=20, command=on_split).pack(pady=6)
    tk.Button(root, text="拆分并合并 PDF", width=20, command=on_split_and_merge).pack(pady=6)
    root.mainloop()


if __name__ == "__main__":
    run_app()
