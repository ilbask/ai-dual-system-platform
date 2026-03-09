// pages/result/result.js
Page({
  data: {
    query: '',
    result: null
  },

  onLoad(options) {
    // 从 URL 参数获取数据
    if (options.data) {
      try {
        const data = JSON.parse(decodeURIComponent(options.data))
        this.setData({
          query: data.query,
          result: data.result
        })
      } catch (e) {
        console.error('解析数据失败:', e)
        wx.showToast({
          title: '数据加载失败',
          icon: 'none'
        })
      }
    }
  },

  // 复制结果
  onCopy() {
    let content = `查询：${this.data.query}\n\n`
    
    if (this.data.result.综合推荐) {
      content += `综合推荐：\n${this.data.result.综合推荐}\n\n`
    }
    
    const platforms = ['小红书推荐', '马蜂窝推荐', '携程推荐', '去哪儿推荐', '驴妈妈推荐']
    platforms.forEach(platform => {
      if (this.data.result[platform]) {
        content += `${platform}：\n${this.data.result[platform]}\n\n`
      }
    })

    wx.setClipboardData({
      data: content,
      success: () => {
        wx.showToast({
          title: '已复制到剪贴板',
          icon: 'success'
        })
      }
    })
  },

  // 新的搜索
  onNewSearch() {
    wx.navigateBack()
  }
})
