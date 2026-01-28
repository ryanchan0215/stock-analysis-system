import os
import datetime

# 要收集的檔案副檔名
INCLUDE_EXTENSIONS = [
    '.js', '.jsx', '.ts', '.tsx',  # JavaScript/TypeScript
    '.json',                        # 配置檔
    '.css', '.scss',                # 樣式
    '.html',                        # HTML
    '.env.local', '.env'            # 環境變數
]

# 要忽略的資料夾
IGNORE_FOLDERS = [
    'node_modules',
    '.next',
    '.git',
    'dist',
    'build',
    '__pycache__',
    '.vscode',
    '.idea'
]

def should_include_file(filepath):
    """判斷是否要收集此檔案"""
    # 檢查副檔名
    _, ext = os.path.splitext(filepath)
    if ext in INCLUDE_EXTENSIONS:
        return True
    
    # 檢查特殊檔案名稱
    basename = os.path.basename(filepath)
    if basename in ['.env.local', '.env', 'package.json', 'tsconfig.json', 'next.config.js']:
        return True
    
    return False

def should_ignore_folder(folder_path):
    """判斷是否要忽略此資料夾"""
    folder_name = os.path.basename(folder_path)
    return folder_name in IGNORE_FOLDERS

def collect_files(root_dir):
    """收集所有符合條件的檔案"""
    collected_files = []
    
    for dirpath, dirnames, filenames in os.walk(root_dir):
        # 移除要忽略的資料夾
        dirnames[:] = [d for d in dirnames if not should_ignore_folder(os.path.join(dirpath, d))]
        
        for filename in filenames:
            filepath = os.path.join(dirpath, filename)
            if should_include_file(filepath):
                collected_files.append(filepath)
    
    return collected_files

def read_file_content(filepath):
    """讀取檔案內容"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except UnicodeDecodeError:
        try:
            with open(filepath, 'r', encoding='latin-1') as f:
                return f.read()
        except:
            return "[無法讀取此檔案 - 編碼錯誤]"
    except Exception as e:
        return f"[無法讀取此檔案 - {str(e)}]"

def generate_output(root_dir, output_file):
    """生成輸出檔案"""
    collected_files = collect_files(root_dir)
    
    with open(output_file, 'w', encoding='utf-8') as out:
        # 寫入標題
        out.write("=" * 80 + "\n")
        out.write("專案檔案收集報告\n")
        out.write(f"生成時間: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        out.write(f"專案路徑: {os.path.abspath(root_dir)}\n")
        out.write("=" * 80 + "\n\n")
        
        # 寫入目錄結構
        out.write("=" * 80 + "\n")
        out.write("📁 專案目錄結構\n")
        out.write("=" * 80 + "\n\n")
        
        for filepath in sorted(collected_files):
            relative_path = os.path.relpath(filepath, root_dir)
            out.write(f"  {relative_path}\n")
        
        out.write(f"\n共 {len(collected_files)} 個檔案\n\n")
        
        # 寫入每個檔案的內容
        out.write("=" * 80 + "\n")
        out.write("📄 檔案內容\n")
        out.write("=" * 80 + "\n\n")
        
        for filepath in sorted(collected_files):
            relative_path = os.path.relpath(filepath, root_dir)
            
            out.write("\n" + "=" * 80 + "\n")
            out.write(f"檔案: {relative_path}\n")
            out.write("=" * 80 + "\n\n")
            
            content = read_file_content(filepath)
            out.write(content)
            out.write("\n\n")
    
    print(f"✅ 成功生成報告: {output_file}")
    print(f"📊 共收集 {len(collected_files)} 個檔案")

if __name__ == "__main__":
    # 當前目錄
    project_root = "."
    
    # 輸出檔案名稱
    output_filename = f"project_summary_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    
    print("🚀 開始收集專案檔案...")
    generate_output(project_root, output_filename)
    print(f"✨ 完成！請查看 {output_filename}")