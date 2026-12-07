"""实战项目 1（Step 1）：本地 PDF 合并 & 拆页小助手

先在终端安装 pypdf（只需装一次）：
    uv add --directory /Users/liang/Documents/python-lab pypdf

运行方式（在终端执行）：
    uv run --directory /Users/liang/Documents/python-lab python /Users/liang/Documents/python-lab/project01_pdf_tool.py
"""

from pathlib import Path
from pypdf import PdfReader, PdfWriter

SANDBOX_DIR = Path(__file__).parent / "pdf_sandbox"


# ============================================================
# 任务 1：合并多个 PDF
# ============================================================
def merge_pdfs(pdf_paths, output_path):
    """把 pdf_paths 列表里的多个 PDF 按顺序合并，保存到 output_path。"""
    writer = PdfWriter()

    # TODO 1: 遍历 pdf_paths 里的每个文件路径 path，
    #   调用 writer.append(path) 把整份 PDF 追加到 writer 里
    #   （也可以用 reader = PdfReader(path) 再逐页 writer.add_page(page)）
    for path in pdf_paths:
        writer.append(path)

    # TODO 2: 用 with open(output_path, "wb") as f: 保存结果
    #   在缩进块里调用 writer.write(f)
    with open(output_path, "wb") as f:
        writer.write(f)


# ============================================================
# 任务 2：截取指定页码范围（拆页）
# ============================================================
def extract_pages(input_path, output_path, start_page, end_page):
    """从 input_path 提取第 start_page 到 end_page 页（人类习惯：从 1 开始计数，包含两端）。"""
    reader = PdfReader(input_path)
    writer = PdfWriter()

    # 提示：reader.pages 就像一个 Python 列表！
    #   人类说的“第 1 页”在 Python 里下标是 0；
    #   切片 [a : b] 是左闭右开，所以第 start_page 到 end_page 页正好对应：
    #   reader.pages[start_page - 1 : end_page]
    #
    # TODO 3: 用 for page in ... 遍历上面切出来的页，调用 writer.add_page(page)
    for page in reader.pages[start_page - 1 : end_page]:
        writer.add_page(page)

    # TODO 4: 同样用 with open(output_path, "wb") as f: 把 writer 写入文件
    with open(output_path, "wb") as f:
        writer.write(f)

def merge_with_ranges(specs: list[tuple[Path, int, int]], output_path):
    writer = PdfWriter()
    for path, start_page, end_page in specs:
        reader = PdfReader(path)
        for page in reader.pages[start_page - 1 : end_page]:
            writer.add_page(page)
    with open(output_path, "wb") as f:
        writer.write(f)
    # 提示：用元组解包 for path, start_page, end_page in specs:
    #   读入 PdfReader(path)，把切片 reader.pages[start_page - 1 : end_page] 逐页 add_page
    # 最后 with open(output_path, "wb") as f: writer.write(f)

if __name__ == "__main__":
    # ============================================================
    # 运行与自动检查（用测试文件夹 pdf_sandbox 里的 doc_a.pdf 和 doc_b.pdf）
    # ============================================================
    doc_a = SANDBOX_DIR / "doc_a.pdf"
    doc_b = SANDBOX_DIR / "doc_b.pdf"
    merged_out = SANDBOX_DIR / "merged.pdf"
    split_out = SANDBOX_DIR / "extracted_2_to_4.pdf"

    print("=== 测试 1：合并 doc_a.pdf (2页) + doc_b.pdf (3页) ===")
    merge_pdfs([doc_a, doc_b], merged_out)
    if merged_out.exists():
        page_count = len(PdfReader(merged_out).pages)
        print(f"已生成 {merged_out.name}，共 {page_count} 页（期望 5 页）")
    else:
        print("尚未生成 merged.pdf，请完成 TODO 1 和 TODO 2。")

    print("\n=== 测试 2：从 merged.pdf 提取第 2 到第 4 页 ===")
    if merged_out.exists():
        extract_pages(merged_out, split_out, start_page=2, end_page=4)
        if split_out.exists():
            page_count = len(PdfReader(split_out).pages)
            print(f"已生成 {split_out.name}，共 {page_count} 页（期望 3 页）")
        else:
            print("尚未生成 extracted_2_to_4.pdf，请完成 TODO 3 和 TODO 4。")
    else:
        print("跳过测试 2：请先完成合并生成 merged.pdf。")


