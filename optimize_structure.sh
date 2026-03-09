#!/bin/bash

# LLM_integrated 项目目录结构优化脚本
# 功能：整理目录结构，删除无用文件，归档旧文件

PROJECT_DIR="/Users/it/debao.huang/langchain_project/LLM_integrated"
cd "$PROJECT_DIR" || exit 1

echo "🧹 开始优化 LLM_integrated 项目目录结构..."
echo ""

# 创建必要的目录结构
echo "📁 创建新的目录结构..."
mkdir -p archive/old_llm_comparison
mkdir -p archive/test_files
mkdir -p archive/docs
mkdir -p scripts/installation
mkdir -p scripts/deployment
mkdir -p static/images
mkdir -p logs

echo "✅ 目录创建完成"
echo ""

# ==================== 1. 归档旧的 LLM 对比工具相关文件 ====================
echo "📦 归档旧的 LLM 对比工具文件..."

# 移动旧的 LLM 对比脚本和文档
[ -f "large_model_comparison_agent.py" ] && mv large_model_comparison_agent.py archive/old_llm_comparison/
[ -f "llm_comparison_result.png" ] && mv llm_comparison_result.png archive/old_llm_comparison/
[ -f "README.md" ] && mv README.md archive/docs/README_OLD_LLM_COMPARISON.md
[ -f "CHANGELOG.md" ] && mv CHANGELOG.md archive/docs/
[ -f "QUICK_START.md" ] && mv QUICK_START.md archive/docs/
[ -f "start.sh" ] && mv start.sh archive/old_llm_comparison/
[ -f "start_background.sh" ] && mv start_background.sh archive/old_llm_comparison/
[ -f "status.sh" ] && mv status.sh archive/old_llm_comparison/
[ -f "stop.sh" ] && mv stop.sh archive/old_llm_comparison/

echo "   ✓ 已归档 LLM 对比工具相关文件"

# ==================== 2. 归档测试文件 ====================
echo "📦 归档测试文件..."

[ -f "test_dependencies.py" ] && mv test_dependencies.py archive/test_files/
[ -f "test_font.py" ] && mv test_font.py archive/test_files/
[ -f "font_test_result.png" ] && mv font_test_result.png archive/test_files/

echo "   ✓ 已归档测试文件"

# ==================== 3. 移动日志文件 ====================
echo "📦 整理日志文件..."

[ -f "llm_agent.log" ] && mv llm_agent.log logs/
[ -f "travel_web.log" ] && mv travel_web.log logs/
[ -f "*.log" ] && mv *.log logs/ 2>/dev/null

echo "   ✓ 已移动日志文件到 logs/ 目录"

# ==================== 4. 移动图片资源 ====================
echo "📦 整理图片资源..."

[ -f "miniprogram_icon_v1.png" ] && mv miniprogram_icon_v1.png static/images/
[ -f "miniprogram_icon_v2.png" ] && mv miniprogram_icon_v2.png static/images/
[ -f "miniprogram_icon_v3.png" ] && mv miniprogram_icon_v3.png static/images/

echo "   ✓ 已移动图片文件到 static/images/ 目录"

# ==================== 5. 移动脚本文件 ====================
echo "📦 整理脚本文件..."

# 安装脚本
[ -f "install_dependencies.sh" ] && mv install_dependencies.sh scripts/installation/
[ -f "install_web_dependencies.sh" ] && mv install_web_dependencies.sh scripts/installation/

# 部署脚本
[ -f "start_travel_web.sh" ] && mv start_travel_web.sh scripts/deployment/
[ -f "start_travel_web_bg.sh" ] && mv start_travel_web_bg.sh scripts/deployment/
[ -f "stop_travel_web.sh" ] && mv stop_travel_web.sh scripts/deployment/

# 工具脚本（图片裁剪）
[ -f "crop_icon_sips.sh" ] && mv crop_icon_sips.sh archive/test_files/
[ -f "crop_miniprogram_icon.sh" ] && mv crop_miniprogram_icon.sh archive/test_files/

echo "   ✓ 已移动脚本文件到对应目录"

# ==================== 6. 整理文档 ====================
echo "📦 整理文档..."

[ -f "QUICK_START_WEB.md" ] && mv QUICK_START_WEB.md docs/ 2>/dev/null || echo "   ⚠ QUICK_START_WEB.md 不存在"
[ -f "START_TRAVEL_SYSTEM.md" ] && mv START_TRAVEL_SYSTEM.md docs/ 2>/dev/null || echo "   ⚠ START_TRAVEL_SYSTEM.md 不存在"

# 将 TRAVEL_README.md 作为主 README
if [ -f "TRAVEL_README.md" ]; then
    cp TRAVEL_README.md README.md
    mv TRAVEL_README.md archive/docs/
    echo "   ✓ 已将 TRAVEL_README.md 设为主 README"
fi

echo "   ✓ 已整理文档文件"

# ==================== 7. 清理缓存文件 ====================
echo "🗑️  清理缓存文件..."

rm -rf __pycache__
find . -name "*.pyc" -delete
find . -name "*.pyo" -delete
find . -name ".DS_Store" -delete
rm -f .pid 2>/dev/null

echo "   ✓ 已清理缓存文件"

echo ""
echo "✨ 目录优化完成！"
echo ""
echo "📊 新的目录结构："
echo ""
echo "LLM_integrated/"
echo "├── 📄 README.md                    # 主文档（旅游系统）"
echo "├── 📄 app.py                       # Flask Web 应用"
echo "├── 📄 travel_advisor.py            # 旅游建议核心逻辑"
echo "├── 📄 env_template.txt             # 环境变量模板"
echo "├── 📁 templates/                   # HTML 模板"
echo "│   └── index.html"
echo "├── 📁 static/                      # 静态资源"
echo "│   └── images/                     # 图片文件"
echo "│       ├── miniprogram_icon_v1.png"
echo "│       ├── miniprogram_icon_v2.png"
echo "│       └── miniprogram_icon_v3.png"
echo "├── 📁 scripts/                     # 脚本文件"
echo "│   ├── installation/               # 安装脚本"
echo "│   │   ├── install_dependencies.sh"
echo "│   │   └── install_web_dependencies.sh"
echo "│   └── deployment/                 # 部署脚本"
echo "│       ├── start_travel_web.sh"
echo "│       ├── start_travel_web_bg.sh"
echo "│       └── stop_travel_web.sh"
echo "├── 📁 docs/                        # 文档"
echo "│   ├── QUICK_START_WEB.md"
echo "│   └── START_TRAVEL_SYSTEM.md"
echo "├── 📁 logs/                        # 日志文件"
echo "│   ├── llm_agent.log"
echo "│   └── travel_web.log"
echo "└── 📁 archive/                     # 归档文件"
echo "    ├── old_llm_comparison/         # 旧的 LLM 对比工具"
echo "    ├── test_files/                 # 测试文件"
echo "    └── docs/                       # 旧文档"
echo ""
echo "💡 提示："
echo "   - 所有旧的 LLM 对比工具文件已归档到 archive/old_llm_comparison/"
echo "   - 测试文件已归档到 archive/test_files/"
echo "   - 旧文档已归档到 archive/docs/"
echo "   - 如需恢复，可从 archive/ 目录中找回"
echo ""
echo "🚀 下一步："
echo "   cd scripts/deployment"
echo "   ./start_travel_web.sh"
echo ""
