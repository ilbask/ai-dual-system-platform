// app.js
App({
  globalData: {
    // 后端 API 地址（需要配置为你的服务器地址）
    apiBase: 'https://your-domain.com/api',  // 生产环境
    // apiBase: 'http://localhost:5001/api',  // 开发环境（需要在微信开发者工具中开启"不校验合法域名"）
    
    // 用户历史记录
    searchHistory: [],
    
    // AI 引擎信息
    aiInfo: null
  },

  onLaunch() {
    // 小程序启动时执行
    console.log('智能旅游推荐小程序启动')
    
    // 加载历史记录
    this.loadSearchHistory()
    
    // 获取 AI 引擎信息
    this.getAIInfo()
  },

  // 加载搜索历史
  loadSearchHistory() {
    try {
      const history = wx.getStorageSync('searchHistory')
      if (history) {
        this.globalData.searchHistory = JSON.parse(history)
      }
    } catch (e) {
      console.error('加载历史记录失败:', e)
    }
  },

  // 保存搜索历史
  saveSearchHistory(query, result) {
    try {
      const history = this.globalData.searchHistory
      
      // 添加新记录（最多保存20条）
      history.unshift({
        query: query,
        result: result,
        timestamp: Date.now()
      })
      
      // 限制历史记录数量
      if (history.length > 20) {
        history.pop()
      }
      
      this.globalData.searchHistory = history
      wx.setStorageSync('searchHistory', JSON.stringify(history))
    } catch (e) {
      console.error('保存历史记录失败:', e)
    }
  },

  // 清空搜索历史
  clearSearchHistory() {
    try {
      this.globalData.searchHistory = []
      wx.removeStorageSync('searchHistory')
    } catch (e) {
      console.error('清空历史记录失败:', e)
    }
  },

  // 获取 AI 引擎信息
  getAIInfo() {
    wx.request({
      url: `${this.globalData.apiBase}/ai-info`,
      method: 'GET',
      success: (res) => {
        if (res.statusCode === 200) {
          this.globalData.aiInfo = res.data
        }
      },
      fail: (err) => {
        console.error('获取 AI 信息失败:', err)
      }
    })
  }
})
