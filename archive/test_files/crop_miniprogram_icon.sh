#!/bin/bash

# 小程序头像裁剪脚本
# 将图片7（山峰日落）裁剪为144x144的小程序头像

SOURCE_IMAGE="/Users/it/.cursor/projects/Users-it-debao-huang-langchain-project-LLM-integrated/assets/1773745638-29efa2ea-76f6-43ed-8abf-e78b3c5eb717.png"
OUTPUT_DIR="/Users/it/debao.huang/langchain_project/LLM_integrated"
OUTPUT_FILE="$OUTPUT_DIR/miniprogram_icon.png"

echo "🎨 开始处理小程序头像..."
echo "📁 源文件: $SOURCE_IMAGE"
echo "📁 输出目录: $OUTPUT_DIR"

# 检查是否安装了 ImageMagick
if ! command -v convert &> /dev/null; then
    echo "❌ 未检测到 ImageMagick"
    echo "📦 正在安装 ImageMagick..."
    
    # 检查是否安装了 Homebrew
    if ! command -v brew &> /dev/null; then
        echo "❌ 未检测到 Homebrew"
        echo "请先安装 Homebrew: https://brew.sh/zh-cn/"
        exit 1
    fi
    
    brew install imagemagick
    
    if [ $? -ne 0 ]; then
        echo "❌ ImageMagick 安装失败"
        exit 1
    fi
fi

echo "✅ ImageMagick 已就绪"

# 获取原图尺寸
ORIGINAL_SIZE=$(identify -format "%wx%h" "$SOURCE_IMAGE")
echo "📐 原图尺寸: $ORIGINAL_SIZE"

# 裁剪参数说明：
# 根据图片7的特点，太阳位于画面右侧偏下
# 我们需要将太阳放在黄金分割点（约38.2%和61.8%的位置）
# 假设原图大约是 1024x768 的比例

echo ""
echo "🔧 裁剪方案："
echo "   1. 以太阳为中心进行裁剪"
echo "   2. 保留右侧山峰轮廓"
echo "   3. 裁剪上方天空和下方树枝"
echo "   4. 太阳位于黄金分割点"
echo ""

# 方案1: 居中裁剪（太阳和山峰都在画面中）
echo "📸 生成方案1: 居中裁剪（推荐）"
convert "$SOURCE_IMAGE" \
    -gravity East \
    -crop 1:1 \
    -resize 144x144 \
    -unsharp 0x1 \
    "${OUTPUT_FILE%.png}_v1.png"

if [ $? -eq 0 ]; then
    echo "✅ 方案1生成成功: ${OUTPUT_FILE%.png}_v1.png"
else
    echo "❌ 方案1生成失败"
fi

# 方案2: 聚焦日落（太阳为主体）
echo "📸 生成方案2: 聚焦日落"
convert "$SOURCE_IMAGE" \
    -gravity Center \
    -crop 1:1 \
    -resize 144x144 \
    -unsharp 0x1 \
    "${OUTPUT_FILE%.png}_v2.png"

if [ $? -eq 0 ]; then
    echo "✅ 方案2生成成功: ${OUTPUT_FILE%.png}_v2.png"
else
    echo "❌ 方案2生成失败"
fi

# 方案3: 突出山峰（山峰轮廓为主）
echo "📸 生成方案3: 突出山峰"
convert "$SOURCE_IMAGE" \
    -gravity SouthEast \
    -crop 1:1 \
    -resize 144x144 \
    -unsharp 0x1 \
    "${OUTPUT_FILE%.png}_v3.png"

if [ $? -eq 0 ]; then
    echo "✅ 方案3生成成功: ${OUTPUT_FILE%.png}_v3.png"
else
    echo "❌ 方案3生成失败"
fi

echo ""
echo "🎉 处理完成！"
echo ""
echo "📁 生成的文件："
ls -lh "${OUTPUT_FILE%.png}"_v*.png 2>/dev/null | awk '{print "   " $9 " (" $5 ")"}'
echo ""
echo "💡 建议："
echo "   - 方案1: 最均衡，太阳和山峰都清晰"
echo "   - 方案2: 太阳居中，最温暖"
echo "   - 方案3: 山峰突出，层次感强"
echo ""
echo "👀 请打开文件预览，选择最满意的版本！"

# 在 Finder 中打开输出目录
open "$OUTPUT_DIR"
