#!/bin/bash

# 使用 macOS 自带的 sips 命令裁剪小程序头像
# sips 是 macOS 内置工具，无需额外安装

SOURCE_IMAGE="/Users/it/.cursor/projects/Users-it-debao-huang-langchain-project-LLM-integrated/assets/1773745638-29efa2ea-76f6-43ed-8abf-e78b3c5eb717.png"
OUTPUT_DIR="/Users/it/debao.huang/langchain_project/LLM_integrated"

echo "🎨 开始处理小程序头像（使用 macOS sips）..."
echo "📁 源文件: $SOURCE_IMAGE"

# 获取原图尺寸
WIDTH=$(sips -g pixelWidth "$SOURCE_IMAGE" | tail -1 | awk '{print $2}')
HEIGHT=$(sips -g pixelHeight "$SOURCE_IMAGE" | tail -1 | awk '{print $2}')

echo "📐 原图尺寸: ${WIDTH}x${HEIGHT}"

# 计算正方形裁剪尺寸（取短边）
if [ $WIDTH -lt $HEIGHT ]; then
    CROP_SIZE=$WIDTH
else
    CROP_SIZE=$HEIGHT
fi

echo "✂️  裁剪尺寸: ${CROP_SIZE}x${CROP_SIZE}"

# 方案1: 居中裁剪
echo ""
echo "📸 方案1: 居中裁剪（太阳和山峰均衡）"
OUTPUT_V1="$OUTPUT_DIR/miniprogram_icon_v1.png"
cp "$SOURCE_IMAGE" "$OUTPUT_V1"

# 计算居中裁剪的起始点
CENTER_X=$(( ($WIDTH - $CROP_SIZE) / 2 ))
CENTER_Y=$(( ($HEIGHT - $CROP_SIZE) / 2 ))

sips --cropToHeightWidth $CROP_SIZE $CROP_SIZE \
     --cropOffset $CENTER_Y $CENTER_X \
     -s format png \
     "$OUTPUT_V1" >/dev/null 2>&1

# 缩放到144x144
sips -Z 144 "$OUTPUT_V1" >/dev/null 2>&1
echo "✅ 生成: $OUTPUT_V1"

# 方案2: 右侧裁剪（突出太阳和山峰）
echo "📸 方案2: 右侧裁剪（突出日落和山峰）"
OUTPUT_V2="$OUTPUT_DIR/miniprogram_icon_v2.png"
cp "$SOURCE_IMAGE" "$OUTPUT_V2"

# 从右侧开始裁剪
RIGHT_X=$(( $WIDTH - $CROP_SIZE ))
RIGHT_Y=$(( ($HEIGHT - $CROP_SIZE) / 2 ))

sips --cropToHeightWidth $CROP_SIZE $CROP_SIZE \
     --cropOffset $RIGHT_Y $RIGHT_X \
     -s format png \
     "$OUTPUT_V2" >/dev/null 2>&1

sips -Z 144 "$OUTPUT_V2" >/dev/null 2>&1
echo "✅ 生成: $OUTPUT_V2"

# 方案3: 黄金分割点裁剪（艺术构图）
echo "📸 方案3: 黄金分割点裁剪（艺术构图）"
OUTPUT_V3="$OUTPUT_DIR/miniprogram_icon_v3.png"
cp "$SOURCE_IMAGE" "$OUTPUT_V3"

# 太阳位于右侧约2/3位置，使用黄金分割
GOLDEN_X=$(( ($WIDTH - $CROP_SIZE) * 2 / 3 ))
GOLDEN_Y=$(( ($HEIGHT - $CROP_SIZE) / 3 ))

sips --cropToHeightWidth $CROP_SIZE $CROP_SIZE \
     --cropOffset $GOLDEN_Y $GOLDEN_X \
     -s format png \
     "$OUTPUT_V3" >/dev/null 2>&1

sips -Z 144 "$OUTPUT_V3" >/dev/null 2>&1
echo "✅ 生成: $OUTPUT_V3"

echo ""
echo "🎉 处理完成！已生成3个版本的小程序头像（144x144px）"
echo ""
echo "📁 生成的文件："
ls -lh "$OUTPUT_DIR"/miniprogram_icon_v*.png 2>/dev/null | awk '{print "   " $9 " (" $5 ")"}'
echo ""
echo "💡 版本说明："
echo "   📍 方案1 (v1): 居中裁剪 - 太阳和山峰均衡分布"
echo "   📍 方案2 (v2): 右侧裁剪 - 突出日落和山峰轮廓"
echo "   📍 方案3 (v3): 黄金分割 - 太阳位于黄金分割点，艺术感强"
echo ""
echo "👀 正在打开预览..."

# 在 Finder 中打开文件
open "$OUTPUT_DIR"/miniprogram_icon_v*.png
