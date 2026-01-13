# save as upload_to_git.py
import os
import subprocess
import sys
from pathlib import Path
from datetime import datetime

def create_gitignore(project_dir="."):
    """创建适合 ACVTT 项目的 .gitignore 文件"""
    gitignore_content = """# ACVTT Project Git Ignore Rules
# 数据文件夹（太大，不上传）
datasets/
outputs/
checkpoints/
logs/
results/
fusion_data/
.ipynb_checkpoints/

# 大文件/模型文件
*.pt
*.pth
*.pth.tar
*.ckpt
*.npy
*.npz
*.h5
*.hdf5
*.h5py
*.zip
*.tar.gz
*.7z

# 训练中间文件
events.out.tfevents.*
*.tfevents.*
tensorboard/

# Python 缓存和虚拟环境
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
dist/
*.egg-info/
.installed.cfg
*.egg
.venv/
venv/
env/
ENV/
env.bak/
venv.bak/
pip-wheel-metadata/

# IDE 和编辑器
.vscode/
.idea/
*.swp
*.swo
*~
*.code-workspace

# 操作系统文件
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db
desktop.ini

# 日志文件
*.log
*.log.*
npm-debug.log*
yarn-debug.log*
yarn-error.log*

# 临时文件
*.tmp
*.temp
*.cache
.cache/
.coverage
.coverage.*
htmlcov/
.pytest_cache/
.mypy_cache/
*.pid
*.seed
*.pid.lock

# 配置文件（可选上传，这里排除备份文件）
*.bak
*.backup
*.old

# Jupyter Notebook
.ipynb_checkpoints/
*.ipynb_checkpoints
"""

    gitignore_path = Path(project_dir) / ".gitignore"
    
    # 如果 .gitignore 已存在，备份
    if gitignore_path.exists():
        backup_path = gitignore_path.with_suffix('.gitignore.bak')
        gitignore_path.rename(backup_path)
        print(f"📁 已备份旧 .gitignore 到 {backup_path}")
    
    # 写入新的 .gitignore
    with open(gitignore_path, 'w', encoding='utf-8') as f:
        f.write(gitignore_content)
    
    print(f"✅ 已创建 .gitignore 在 {gitignore_path}")
    return gitignore_path

def check_git_installed():
    """检查是否安装了 git"""
    try:
        subprocess.run(['git', '--version'], check=True, capture_output=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def init_git_repo(project_dir="."):
    """初始化 Git 仓库"""
    os.chdir(project_dir)
    
    # 检查是否已经是 Git 仓库
    if Path(".git").exists():
        print("ℹ️  已经是 Git 仓库")
        return True
    
    # 初始化
    result = subprocess.run(['git', 'init'], capture_output=True, text=True)
    if result.returncode == 0:
        print("✅ Git 仓库初始化成功")
        return True
    else:
        print(f"❌ Git 初始化失败: {result.stderr}")
        return False

def configure_git_user():
    """配置 Git 用户信息（如果未配置）"""
    try:
        # 检查是否已配置
        email = subprocess.run(['git', 'config', 'user.email'], 
                             capture_output=True, text=True).stdout.strip()
        name = subprocess.run(['git', 'config', 'user.name'],
                            capture_output=True, text=True).stdout.strip()
        
        if not email or not name:
            print("🔧 配置 Git 用户信息:")
            email = input("请输入邮箱 (例如: name@example.com): ") or "user@example.com"
            name = input("请输入用户名: ") or "AutoDL User"
            
            subprocess.run(['git', 'config', 'user.email', email], check=True)
            subprocess.run(['git', 'config', 'user.name', name], check=True)
            print("✅ Git 用户信息已配置")
    except:
        pass

def add_and_commit(project_dir="."):
    """添加文件并提交"""
    os.chdir(project_dir)
    
    # 添加所有文件
    print("📦 添加文件中...")
    add_result = subprocess.run(['git', 'add', '.'], capture_output=True, text=True)
    if add_result.returncode != 0:
        print(f"⚠️  添加文件时警告: {add_result.stderr}")
    
    # 检查状态
    status_result = subprocess.run(['git', 'status', '--short'], 
                                  capture_output=True, text=True)
    if not status_result.stdout.strip():
        print("ℹ️  没有需要提交的文件变化")
        return False
    
    # 提交AC
    commit_message = f"Auto commit: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    print(f"💾 提交: {commit_message}")
    commit_result = subprocess.run(['git', 'commit', '-m', commit_message],
                                  capture_output=True, text=True)
    
    if commit_result.returncode == 0:
        print("✅ 提交成功")
        return True
    else:
        print(f"❌ 提交失败: {commit_result.stderr}")
        return False

def setup_remote_repo():
    """设置远程仓库"""
    print("\n🔗 配置远程仓库:")
    print("1. 请在 GitHub 上创建新仓库: https://github.com/new")
    print("2. 仓库名建议: ACVTT_RUN")
    print("3. 不要初始化 README、.gitignore 等文件")
    
    repo_url = input("\n请输入远程仓库 URL (例如: https://github.com/用户名/ACVTT_RUN.git): ").strip()
    
    if not repo_url:
        print("ℹ️  跳过远程仓库设置")
        return None
    
    try:
        # 添加远程仓库
        subprocess.run(['git', 'remote', 'add', 'origin', repo_url], check=True)
        print(f"✅ 已添加远程仓库: {repo_url}")
        return repo_url
    except subprocess.CalledProcessError as e:
        print(f"❌ 添加远程仓库失败: {e}")
        return None

def push_to_remote(branch="main"):
    """推送到远程仓库"""
    try:
        # 重命名分支
        subprocess.run(['git', 'branch', '-M', branch], check=True)
        
        print(f"🚀 推送到远程仓库 (分支: {branch})...")
        push_result = subprocess.run(['git', 'push', '-u', 'origin', branch],
                                    capture_output=True, text=True)
        
        if push_result.returncode == 0:
            print("✅ 推送成功!")
            return True
        else:
            # 尝试强制推送（如果是首次）
            if "failed to push some refs" in push_result.stderr:
                print("⚠️  尝试强制推送...")
                force_result = subprocess.run(['git', 'push', '-u', 'origin', branch, '--force'],
                                            capture_output=True, text=True)
                if force_result.returncode == 0:
                    print("✅ 强制推送成功!")
                    return True
            print(f"❌ 推送失败: {push_result.stderr}")
            return False
    except subprocess.CalledProcessError as e:
        print(f"❌ 推送失败: {e}")
        return False

def main():
    """主函数"""
    print("=" * 50)
    print("ACVTT 项目 Git 上传工具")
    print("=" * 50)
    
    # 检查 git 是否安装
    if not check_git_installed():
        print("❌ 未安装 Git，请先安装: apt-get install git")
        return
    
    # 获取项目目录
    project_dir = input(f"请输入项目目录 [默认: {os.getcwd()}]: ").strip()
    if not project_dir:
        project_dir = os.getcwd()
    
    project_dir = Path(project_dir).absolute()
    
    if not project_dir.exists():
        print(f"❌ 目录不存在: {project_dir}")
        return
    
    print(f"📁 项目目录: {project_dir}")
    
    # 步骤1: 创建 .gitignore
    print("\n1. 创建 .gitignore 文件...")
    create_gitignore(project_dir)
    
    # 步骤2: 初始化 Git 仓库
    print("\n2. 初始化 Git 仓库...")
    if not init_git_repo(project_dir):
        return
    
    # 步骤3: 配置用户信息
    print("\n3. 配置 Git 用户...")
    configure_git_user()
    
    # 步骤4: 添加并提交
    print("\n4. 提交文件...")
    if not add_and_commit(project_dir):
        print("ℹ️  没有文件需要提交")
        return
    
    # 步骤5: 设置远程仓库
    print("\n5. 设置远程仓库...")
    repo_url = setup_remote_repo()
    
    if repo_url:
        # 步骤6: 推送到远程
        print("\n6. 推送到 GitHub...")
        push_to_remote()
    
    # 显示总结信息
    print("\n" + "=" * 50)
    print("上传完成！")
    print("=" * 50)
    
    # 显示 Git 状态
    print("\n📊 当前状态:")
    subprocess.run(['git', 'status'], cwd=project_dir)
    
    print("\n🌐 远程仓库:")
    subprocess.run(['git', 'remote', '-v'], cwd=project_dir)
    
    print("\n📁 项目结构预览:")
    subprocess.run(['find', '.', '-type', 'f', '-name', "*.py", '-o', '-name', "*.json", 
                   '-o', '-name', "*.md", '-o', '-name', "*.txt", '-o', '-name', "*.yaml", 
                   '-o', '-name', "*.yml"], 
                  cwd=project_dir, capture_output=True, text=True)
    
    print("\n💡 后续操作:")
    print("1. 查看 GitHub 仓库: 打开浏览器访问你的仓库")
    print("2. 更新代码: 修改文件后运行 'git add . && git commit -m \"message\" && git push'")
    print("3. 拉取更新: git pull origin main")

if __name__ == "__main__":
    main()